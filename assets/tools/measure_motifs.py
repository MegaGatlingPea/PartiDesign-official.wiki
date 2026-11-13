#!/usr/bin/env python3
"""Measure the three Wiki motif examples without changing any structure.

Requires Python >=3.10, NumPy, PyYAML and Biotite (its lightweight CIF parser
only). No PartiDesign checkout, model, GPU, network or downloaded data is used.
From a cloned Wiki, using an environment containing those dependencies:

  python assets/tools/measure_motifs.py --wiki-root . \
      --output assets/measurements/motifs.json

The representative filenames are the selections in the Wiki figure evidence.
Mappings come from task.yaml source contigs and the selected native result.csv
row's resolved output contig; no geometric or nearest-atom matching is used.
These three tasks have either an explicit atom-name list or no narrowing.
The script intentionally rejects unsupported selections, alternate locations,
ambiguous residues, duplicate/missing atoms, and nonfinite coordinates.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import re
import sys
from dataclasses import dataclass
from pathlib import Path

import numpy as np
import yaml
from biotite.structure.io import pdbx


CASES = {
    "protein-motif": ("sample1.cif", "1YCR p53 motif"),
    "rna-motif": ("sample1.cif", "1Q75 RNA motif, first model"),
    "modified-peptide-motif": ("sample2_score_rank1.cif", "supplied modified MK8 peptide"),
}
ABSENT = {"", ".", "?"}
SOURCE_SEGMENT = re.compile(r"([A-Za-z_]+)(\d+)(?:-(\d+))?")
GAP = re.compile(r"(\d+)(?:-(\d+))?")


def require(condition, message):
    if not condition:
        raise ValueError(message)


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


@dataclass(frozen=True)
class Atom:
    chain: str
    residue: int
    component: str
    name: str
    element: str
    coord: tuple[float, float, float]
    label_chain: str
    insertion: str = ""


def cif_rows(path, category):
    block = pdbx.CIFFile.read(path).block
    if category not in block:
        return []
    table = block[category]
    columns = {name: table[name].as_array(str) for name in table}
    return [dict((name, values[i]) for name, values in columns.items())
            for i in range(table.row_count)]


def read_atoms(path):
    """Read finite non-H/D/T atoms from the first model, preserving file values.

    Structural residue numbers follow native selectors: PDB residue numbers,
    and CIF label_seq_id. All three cases have identical label/author chains.
    The explicit alternate-location rejection is sufficient for these files;
    it does not attempt to reimplement the native reader's altloc arbitration.
    """
    atoms = []
    if path.suffix.lower() == ".pdb":
        first_model = None
        active = True
        for line in path.read_text().splitlines():
            record = line[:6].strip()
            if record == "MODEL":
                model = line[10:14].strip()
                if first_model is None:
                    first_model = model
                active = model == first_model
            elif record == "ENDMDL":
                active = False
            elif active and record in {"ATOM", "HETATM"}:
                require(not line[16:17].strip(), f"alternate location in {path}")
                name = line[12:16].strip()
                element = line[76:78].strip().upper() or name.lstrip("0123456789")[:1]
                atoms.append(Atom(line[21:22].strip(), int(line[22:26]),
                                  line[17:20].strip(), name, element,
                                  tuple(float(line[a:b]) for a, b in ((30, 38), (38, 46), (46, 54))),
                                  line[21:22].strip(), line[26:27].strip()))
    else:
        rows = cif_rows(path, "atom_site")
        require(rows, f"no atom_site rows in {path}")
        model = rows[0].get("pdbx_PDB_model_num", "1")
        for row in rows:
            if row.get("pdbx_PDB_model_num", "1") != model:
                continue
            require(row.get("label_alt_id", ".") in ABSENT, f"alternate location in {path}")
            chain = row.get("auth_asym_id", "")
            if chain in ABSENT:
                chain = row["label_asym_id"]
            require(chain == row["label_asym_id"], f"unsupported differing label/author chain in {path}")
            atoms.append(Atom(chain, int(row["label_seq_id"]), row["label_comp_id"],
                              row["label_atom_id"], row["type_symbol"].upper(),
                              tuple(float(row[f"Cartn_{axis}"]) for axis in "xyz"),
                              row["label_asym_id"],
                              "" if row.get("pdbx_PDB_ins_code", ".") in ABSENT
                              else row["pdbx_PDB_ins_code"]))
    atoms = [a for a in atoms if a.element not in {"H", "D", "T"}
             and a.component not in {"HOH", "WAT", "DOD", "H2O"}]
    require(atoms, f"no non-hydrogen atoms in {path}")
    require(all(np.isfinite(a.coord).all() for a in atoms), f"nonfinite coordinate in {path}")
    return atoms


def residue(atoms, chain, number):
    rows = [a for a in atoms if a.chain == chain and a.residue == number]
    require(rows, f"missing residue {chain}{number}")
    require(len({(a.label_chain, a.insertion, a.component) for a in rows}) == 1,
            f"ambiguous residue {chain}{number}")
    require(not rows[0].insertion, f"unsupported insertion code at {chain}{number}")
    by_name = {a.name: a for a in rows}
    require(len(by_name) == len(rows), f"duplicate atom at {chain}{number}")
    return by_name


def segment_residues(text, atoms):
    match = SOURCE_SEGMENT.fullmatch(text)
    require(match is not None, f"unsupported residue segment {text!r}")
    chain, start, end = match.group(1), int(match.group(2)), int(match.group(3) or match.group(2))
    numbers = list(dict.fromkeys(a.residue for a in atoms if a.chain == chain))
    require(start in numbers and end in numbers, f"missing endpoints in {text!r}")
    lo, hi = numbers.index(start), numbers.index(end)
    require(lo <= hi, f"reversed source segment {text!r}")
    return [(chain, number) for number in numbers[lo:hi + 1]]


def resolved_mapping(entry, row, source, output, chain):
    source_segments = entry["token"].split("/")
    output_segments = row["contig_string"].split("/")
    require(len(source_segments) == len(output_segments), "Task/CSV contig segment count differs")
    mapping = []
    position = 1
    for source_term, output_term in zip(source_segments, output_segments):
        gap = GAP.fullmatch(source_term)
        if gap:
            require(output_term.isdigit(), f"CSV gap is unresolved: {output_term!r}")
            count = int(output_term)
            require(int(gap.group(1)) <= count <= int(gap.group(2) or gap.group(1)),
                    f"resolved gap {count} outside Task range {source_term}")
            position += count
        else:
            source_residues = segment_residues(source_term, source)
            output_residues = segment_residues(output_term, output)
            require(len(source_residues) == len(output_residues), "Task/CSV motif lengths differ")
            require(all(s[0] == chain for s in source_residues), "cross-chain source motif")
            require(output_residues == [(chain, position + i) for i in range(len(source_residues))],
                    "CSV motif positions conflict with resolved gaps")
            mapping.extend(zip(source_residues, output_residues))
            position += len(source_residues)
    require(position - 1 == int(row["token_length"]), "CSV token_length conflicts with contig")
    require(len({(a.label_chain, a.residue) for a in output if a.chain == chain}) == position - 1,
            "output chain length conflicts with CSV")
    require(len({a for a, _ in mapping}) == len(mapping), "duplicate source motif residue")
    return mapping


def kabsch(source, output):
    """Equal-weight, proper rigid least-squares fit; source @ R + t -> output."""
    p_center, q_center = source.mean(axis=0), output.mean(axis=0)
    u, singular_values, vt = np.linalg.svd((source - p_center).T @ (output - q_center))
    correction = np.eye(3)
    correction[-1, -1] = 1.0 if np.linalg.det(u @ vt) >= 0 else -1.0
    rotation = u @ correction @ vt
    translation = q_center - p_center @ rotation
    fitted = source @ rotation + translation
    return fitted, rotation, translation, singular_values


def rmsd(delta):
    return float(np.sqrt(np.mean(np.sum(delta * delta, axis=1))))


def connection_orders(path, endpoints):
    orders = []
    for row in cif_rows(path, "struct_conn"):
        pair = frozenset((row[f"ptnr{i}_label_asym_id"], int(row[f"ptnr{i}_label_seq_id"]),
                          row[f"ptnr{i}_label_atom_id"]) for i in (1, 2))
        if pair == endpoints:
            orders.append(row["pdbx_value_order"].lower())
    require(len(orders) == 1, "MK8 CE pair needs one unambiguous struct_conn record")
    require(orders[0] in {"doub", "double"}, "MK8 CE pair is not an explicit double bond")
    return "double"


def measure_case(root, case):
    filename, reference = CASES[case]
    case_dir = root / "assets" / "cases" / case
    task_path = case_dir / "task.yaml"
    task_document = yaml.safe_load(task_path.read_text())
    require(set(task_document) == {case}, f"unexpected Task keys for {case}")
    task = task_document[case]
    require(len(task["condition"]["contig"]) == 1, "expected one design-chain contig")
    chain, entry = next(iter(task["condition"]["contig"].items()))
    source_path = case_dir / task["input"]
    csv_path = case_dir / "results" / "recorded" / case / "result.csv"
    with csv_path.open(newline="") as stream:
        rows = [row for row in csv.DictReader(stream) if row["filename"] == filename]
    require(len(rows) == 1, f"selected output needs exactly one CSV row: {filename}")
    row = rows[0]
    require(not row.get("error"), "selected native row reports an error")
    require(row["design_chain_id"] == chain, "Task/CSV chain differs")
    output_path = csv_path.parent / filename
    source, output = read_atoms(source_path), read_atoms(output_path)
    mapping = resolved_mapping(entry, row, source, output, chain)
    narrowing = entry.get("polymer_atom") or {}
    copied = {key for key, _ in mapping}
    narrowed = {}
    for selector, names in narrowing.items():
        selected = segment_residues(selector, source)
        require(len(selected) == 1 and selected[0] in copied, "narrowing is not one copied residue")
        require(isinstance(names, list) and names and all(isinstance(n, str) for n in names),
                "these cases require an explicit nonempty atom list")
        require(len(names) == len(set(names)), "duplicate atom in Task narrowing")
        require(selected[0] not in narrowed, "duplicate narrowing selector")
        narrowed[selected[0]] = names

    pairs, per_residue, expected_tip = [], [], []
    fixed = {(x["chain"], x["res_id"]): x["restype"] for x in json.loads(row["fixed_restypes"])}
    for source_key, output_key in mapping:
        src, dst = residue(source, *source_key), residue(output, *output_key)
        require(next(iter(src.values())).component == next(iter(dst.values())).component,
                f"source/output residue identity differs: {source_key} -> {output_key}")
        names = narrowed.get(source_key, sorted(src))
        for name in names:
            require(name in src and name in dst, f"missing selected atom {source_key}/{output_key}:{name}")
            require(src[name].element == dst[name].element, f"atom element differs for {name}")
            pairs.append((src[name], dst[name]))
        component = next(iter(src.values())).component
        require(fixed.get(output_key) == component, "CSV fixed_restypes conflicts with mapping")
        if source_key in narrowed:
            expected_tip.append(f"{output_key[0]}{output_key[1]}:" + ",".join(names))
        per_residue.append({
            "source": {"chain": source_key[0], "residue": source_key[1], "component": component},
            "output": {"chain": output_key[0], "residue": output_key[1], "component": component},
            "selection": "Task polymer_atom list" if source_key in narrowed else "all available source non-H atoms",
            "atom_names": names, "atom_count": len(names),
            "excluded_source_atom_names": sorted(set(src) - set(names)),
        })
    require(set(fixed) == {key for _, key in mapping}, "CSV fixed_restypes has missing/extra residues")
    require(row["tip_atoms"] == ";".join(expected_tip), "Task narrowing conflicts with CSV tip_atoms")
    p = np.asarray([a.coord for a, _ in pairs], dtype=np.float64)
    q = np.asarray([b.coord for _, b in pairs], dtype=np.float64)
    require(len(p) >= 3, "at least three selected atoms are required")
    fitted, rotation, translation, singular_values = kabsch(p, q)
    index = 0
    for record in per_residue:
        count = record["atom_count"]
        record["rmsd_after_shared_fit_angstrom"] = rmsd(fitted[index:index + count] - q[index:index + count])
        index += count
    report = {
        "case": case, "source_reference": reference,
        "source": {"path": source_path.relative_to(root).as_posix(), "sha256": digest(source_path)},
        "output": {"path": output_path.relative_to(root).as_posix(), "sha256": digest(output_path)},
        "task": {"path": task_path.relative_to(root).as_posix(), "sha256": digest(task_path)},
        "native_csv": {"path": csv_path.relative_to(root).as_posix(), "sha256": digest(csv_path),
                       "filename": row["filename"], "contig_string": row["contig_string"],
                       "tip_atoms": row["tip_atoms"], "postprocess_status": row["postprocess_status"]},
        "task_source_contig": entry["token"], "selected_residue_count": len(mapping),
        "selected_atom_count": len(pairs), "per_residue_mapping": per_residue,
        "rmsd_original_frame_angstrom": rmsd(p - q),
        "rmsd_after_kabsch_fit_angstrom": rmsd(fitted - q),
        "max_atom_deviation_after_fit_angstrom": float(np.linalg.norm(fitted - q, axis=1).max()),
        "fit": {"method": "Kabsch SVD; equal weights; proper rotation; no scaling/reflection",
                "direction": "source @ rotation + translation -> output (row vectors)",
                "atom_selection": "the exact same declared, available non-H atom pairs used in both RMSDs",
                "rotation": rotation.tolist(), "translation_angstrom": translation.tolist(),
                "rotation_determinant": float(np.linalg.det(rotation)),
                "cross_covariance_singular_values": singular_values.tolist()},
    }
    if case == "modified-peptide-motif":
        endpoints = frozenset((chain, r, "CE") for r in (4, 8))
        declared = task["condition"]["bond"]
        native = json.loads(row["bond_constraints"])
        for records, field in ((declared, "resid"), (native, "res_id")):
            matches = [bond for bond in records if frozenset(
                (bond[atom]["chain"], bond[atom][field], bond[atom]["atom"])
                for atom in ("atom1", "atom2")) == endpoints]
            require(len(matches) == 1 and matches[0]["order"] == "double", "Task/CSV MK8 CE pair differs")
        ce_indices = [i for i, (a, _) in enumerate(pairs) if (a.chain, a.residue, a.name) in endpoints]
        require(len(ce_indices) == 2, "MK8 CE atoms missing from full motif selection")
        report["mk8_ce_pair"] = {
            "source_order": connection_orders(source_path, endpoints),
            "output_order": connection_orders(output_path, endpoints),
            "source_distance_angstrom": float(np.linalg.norm(p[ce_indices[0]] - p[ce_indices[1]])),
            "output_distance_angstrom": float(np.linalg.norm(q[ce_indices[0]] - q[ce_indices[1]])),
            "atom_pairs": [{"source": f"{pairs[i][0].chain}{pairs[i][0].residue}:CE",
                            "output": f"{pairs[i][1].chain}{pairs[i][1].residue}:CE",
                            "source_coord_angstrom": p[i].tolist(), "output_coord_angstrom": q[i].tolist(),
                            "deviation_after_shared_fit_angstrom": float(np.linalg.norm(fitted[i] - q[i]))}
                           for i in ce_indices],
        }
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--wiki-root", type=Path, default=Path(__file__).resolve().parents[2])
    parser.add_argument("--case", choices=CASES, action="append", help="default: all three examples")
    parser.add_argument("--output", type=Path, help="write JSON here; otherwise print to stdout")
    args = parser.parse_args()
    try:
        root = args.wiki_root.resolve()
        report = {"units": "angstrom", "coordinate_precision": "float64 from original file coordinate fields",
                  "scope": "representative recorded CIFs; source files and output coordinates remain unmodified",
                  "cases": [measure_case(root, case) for case in (args.case or CASES)]}
        payload = json.dumps(report, indent=2, allow_nan=False) + "\n"
        if args.output:
            args.output.parent.mkdir(parents=True, exist_ok=True)
            args.output.write_text(payload)
        else:
            sys.stdout.write(payload)
    except (ValueError, KeyError, OSError) as exc:
        parser.exit(1, f"motif measurement failed: {exc}\n")


if __name__ == "__main__":
    main()
