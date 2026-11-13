#!/usr/bin/env python3
"""Audit native PartiDesign case CIFs without changing inputs or coordinates.

Requires gemmi, PyYAML and RDKit from the PartiDesign environment. By default,
reads ../cases/*/{task.yaml,results/recorded/CASE_ID/result.csv} relative to this
script. The previous results/design leaf is accepted during migration. Archives
such as results/requested14 and specialized comparison folders are excluded.
Distances are reported in angstroms, with no geometric quality cutoff.

Example, from the cloned Wiki root:
  python assets/tools/audit_topology.py --expect-cases 41 --expect-files 99 \
      --json topology-audit.json --csv topology-audit.csv \
      --markdown topology-audit.md

Exit 1 records topology, identity or inventory errors. Ligand sampling-budget
deviations are reported independently and retain exit 0. Polymer lengths,
fixed ligand graphs, attachment bonds, bond orders and omissions stay strict.
Chemical bonds and orders are checked against explicit CIF records.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import math
import re
import sys
from datetime import datetime, timezone
from collections import Counter, defaultdict
from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path

import gemmi
import yaml
from rdkit import Chem


AA = dict(zip(
    "ARNDCQEGHILKMFPSTWYV",
    "ALA ARG ASN ASP CYS GLN GLU GLY HIS ILE LEU LYS MET PHE PRO SER THR TRP TYR VAL".split(),
))
MISSING = {"", ".", "?"}
ORDERS = {"sing": "single", "single": "single", "1": "single",
          "doub": "double", "double": "double", "2": "double",
          "trip": "triple", "triple": "triple", "3": "triple",
          "arom": "aromatic", "aromatic": "aromatic", "1.5": "aromatic"}


def sha256(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def decoded(value):
    text = str(value)
    return text if text in MISSING else gemmi.cif.as_string(text)


def category(block, prefix):
    table = block.find_mmcif_category(prefix)
    names = [str(tag)[len(prefix):] for tag in table.tags]
    return [dict(zip(names, map(decoded, row))) for row in table]


def integer(value):
    return None if value is None or str(value) in MISSING else int(value)


def json_cell(row, field, default):
    text = row.get(field, "")
    return default if not text else json.loads(text)


def sequence_components(text, modality):
    tokens = re.findall(r"\[[^\[\]]+\]|[A-Za-z]", str(text))
    if "".join(tokens) != str(text):
        raise ValueError(f"Unrecognized polymer sequence syntax: {text!r}")
    result = []
    for token in tokens:
        if token.startswith("["):
            result.append(token[1:-1].upper())
        elif modality in {"protein", "peptide"}:
            result.append(AA.get(token.upper(), "UNK" if token.upper() == "X" else token.upper()))
        elif modality == "dna":
            result.append("D" + token.upper())
        else:
            result.append(token.upper())
    return result


@dataclass(frozen=True)
class Atom:
    atom_id: str
    name: str
    element: str
    component: str
    label_chain: str
    label_seq: str
    auth_chain: str
    auth_seq: str
    insertion: str
    model: str
    xyz: tuple[float, float, float]

    @property
    def heavy(self):
        return self.element.upper() not in {"H", "D", "T"}

    @property
    def residue_key(self):
        # A retained ligand motif and its new atoms may have different author
        # chains. label_asym_id identifies their shared physical output chain.
        seq = self.label_seq if self.label_seq not in MISSING else self.auth_seq
        return self.label_chain, seq, self.insertion, self.component

    def identity(self):
        return {"atom_site_id": self.atom_id, "atom": self.name,
                "element": self.element, "component": self.component,
                "label_asym_id": self.label_chain, "label_seq_id": self.label_seq,
                "auth_asym_id": self.auth_chain, "auth_seq_id": self.auth_seq,
                "insertion_code": self.insertion, "model": self.model}


class Structure:
    def __init__(self, path, *, first_model=False):
        self.path = Path(path)
        self.block = None
        self.atoms = []
        if self.path.suffix.lower() in {".cif", ".mmcif"}:
            doc = gemmi.cif.read(str(self.path))
            if len(doc) != 1:
                raise ValueError(f"Expected one CIF block; found {len(doc)}")
            self.block = doc.sole_block()
            for row in category(self.block, "_atom_site."):
                self.atoms.append(Atom(
                    row["id"], row["label_atom_id"], row["type_symbol"],
                    row["label_comp_id"], row["label_asym_id"], row.get("label_seq_id", "."),
                    row.get("auth_asym_id", row["label_asym_id"]),
                    row.get("auth_seq_id", row.get("label_seq_id", ".")),
                    row.get("pdbx_PDB_ins_code", "."), row.get("pdbx_PDB_model_num", "1"),
                    tuple(float(row[key]) for key in ("Cartn_x", "Cartn_y", "Cartn_z")),
                ))
        else:
            structure = gemmi.read_structure(str(self.path))
            for model_no, model in enumerate(structure, 1):
                for chain in model:
                    for residue in chain:
                        for atom in residue:
                            self.atoms.append(Atom(
                                str(atom.serial), atom.name, atom.element.name, residue.name,
                                chain.name, str(residue.seqid.num), chain.name,
                                str(residue.seqid.num), residue.seqid.icode.strip() or ".",
                                str(model_no), (atom.pos.x, atom.pos.y, atom.pos.z),
                            ))
        if not self.atoms:
            raise ValueError("Structure has no atom rows")
        if first_model:
            first = self.atoms[0].model
            self.atoms = [atom for atom in self.atoms if atom.model == first]
        self.models = sorted({a.model for a in self.atoms})
        self.by_id = {a.atom_id: a for a in self.atoms}
        self.residues = defaultdict(list)
        self.chain_residues = defaultdict(list)
        for atom in self.atoms:
            if atom.residue_key not in self.residues:
                self.chain_residues[atom.label_chain].append(atom.residue_key)
            self.residues[atom.residue_key].append(atom)
        self.bonds = defaultdict(list)
        self.bond_record_errors = []
        if self.block is not None:
            self._read_bonds()

    def _unique_atom(self, candidates, description):
        if len(candidates) != 1:
            raise ValueError(f"{description}: expected one atom; found {len(candidates)}")
        return candidates[0]

    def _connection_atom(self, row, partner):
        prefix = f"ptnr{partner}_"
        candidates = [a for a in self.atoms
                      if a.label_chain == row.get(prefix + "label_asym_id")
                      and a.name == row.get(prefix + "label_atom_id")]
        for field, attribute in (("label_comp_id", "component"),
                                 ("label_seq_id", "label_seq"),
                                 ("auth_asym_id", "auth_chain"),
                                 ("auth_seq_id", "auth_seq")):
            value = row.get(prefix + field, ".")
            if value not in MISSING:
                candidates = [a for a in candidates if getattr(a, attribute) == value]
        ins = row.get(f"pdbx_ptnr{partner}_PDB_ins_code", ".")
        if ins not in MISSING:
            candidates = [a for a in candidates if a.insertion == ins]
        return self._unique_atom(candidates, f"_struct_conn {row.get('id')} partner {partner}")

    def _read_bonds(self):
        for row in category(self.block, "_struct_conn."):
            try:
                left, right = (self._connection_atom(row, n) for n in (1, 2))
                self.bonds[frozenset((left.atom_id, right.atom_id))].append({
                    "category": "_struct_conn", "record": row.get("id"),
                    "order": ORDERS.get(row.get("pdbx_value_order", "").lower(), "unknown"),
                    "raw": row,
                })
            except ValueError as exc:
                self.bond_record_errors.append(str(exc))
        templates = defaultdict(list)
        for row in category(self.block, "_chem_comp_bond."):
            templates[row["comp_id"]].append(row)
        for key, atoms in self.residues.items():
            by_name = defaultdict(list)
            for atom in atoms:
                by_name[atom.name].append(atom)
            for row in templates[key[3]]:
                # CCD templates can include atoms intentionally omitted from a
                # particular product residue; only materialized pairs form edges.
                if row["atom_id_1"] not in by_name or row["atom_id_2"] not in by_name:
                    continue
                try:
                    left = self._unique_atom(by_name[row["atom_id_1"]], "component bond endpoint 1")
                    right = self._unique_atom(by_name[row["atom_id_2"]], "component bond endpoint 2")
                    self.bonds[frozenset((left.atom_id, right.atom_id))].append({
                        "category": "_chem_comp_bond", "record": row["comp_id"],
                        "order": ORDERS.get(row.get("value_order", "").lower(), "unknown"),
                        "raw": row,
                    })
                except ValueError as exc:
                    self.bond_record_errors.append(str(exc))

    def chain_atoms(self, chain):
        return [a for a in self.atoms if a.label_chain == chain]

    def residue(self, chain, resid=None, *, native=False):
        keys = self.chain_residues.get(chain, [])
        if resid is None:
            if len(keys) != 1:
                raise ValueError(f"Chain {chain!r} requires a residue selector ({len(keys)} residues)")
            return self.residues[keys[0]]
        number = int(resid)
        if native and number > 0:
            matches = [key for key in keys if key[1] == str(number)]
            if len(matches) == 1:
                return self.residues[matches[0]]
            raise ValueError(f"Native label residue {chain}{number} resolves to {len(matches)} residues")
        index = number - 1 if number > 0 else len(keys) + number
        if number == 0 or not 0 <= index < len(keys):
            raise ValueError(f"Designed position {chain}{number} is outside {len(keys)} physical residues")
        return self.residues[keys[index]]

    def endpoint(self, spec, *, native=False):
        chain, name = str(spec["chain"]), str(spec["atom"])
        resid = spec.get("resid", spec.get("res_id"))
        candidates = [a for a in self.residue(chain, resid, native=native) if a.name == name]
        atom = self._unique_atom(candidates, f"Endpoint {chain}:{resid}:{name}")
        if native and spec.get("atom_id") is not None and atom.atom_id != str(spec["atom_id"]):
            raise ValueError(f"Native atom ID mismatch: resolved {atom.atom_id}, CSV {spec['atom_id']}")
        return atom


@lru_cache(maxsize=64)
def source_structure(path):
    return Structure(path, first_model=True)


def source_residue(source, chain, number):
    groups = [atoms for atoms in source.residues.values()
              if atoms[0].label_chain == chain
              and atoms[0].auth_seq == str(number)]
    if len(groups) != 1:
        raise ValueError(f"Source residue {chain}{number} resolves to {len(groups)} residues")
    return groups[0]


def descriptors(task, row):
    if task.get("format") == "antibody":
        result = []
        for prefix in ("heavy", "light"):
            chain, seq = row.get(prefix + "_chain"), row.get(prefix + "_sequence")
            if chain and seq:
                result.append({"chain": chain, "modality": "protein", "sequence": seq,
                               "residue_count": len(sequence_components(seq, "protein"))})
        return result
    return json_cell(row, "design_chains", [])


def ligand_smiles_count(text):
    mol = Chem.MolFromSmiles(str(text))
    if mol is None:
        raise ValueError(f"RDKit cannot parse native ligand SMILES {text!r}")
    return mol.GetNumHeavyAtoms()


def recorded_result_dir(case):
    """Prefer the native run/task leaf; accept the former leaf while migrating."""
    for path in (case / "results/recorded" / case.name, case / "results/design"):
        if (path / "result.csv").is_file():
            return path
    return None


def audit_file(case, task, csv_row, path):
    result = {"case": case.name, "filename": path.name, "sha256": sha256(path),
              "relative_path": str(path.relative_to(case)),
              "postprocess_status": csv_row.get("postprocess_status"), "assertions": [],
              "ligand_budget_observations": []}
    assertions = result["assertions"]

    def check(category_name, name, expected, observed, passed, **extra):
        item = {"category": category_name, "assertion": name, "passed": bool(passed),
                "expected": expected, "observed": observed, **extra}
        assertions.append(item)
        return item

    def attempt(category_name, name, action):
        try:
            action()
        except Exception as exc:
            check(category_name, name, "resolvable input", None, False,
                  error=f"{type(exc).__name__}: {exc}")

    def ligand_budget(chain, requested, observed, source):
        values = requested if isinstance(requested, list) else [requested]
        numeric = [value for value in values if isinstance(value, int) and not isinstance(value, bool)]
        matched = observed in numeric if numeric else None
        nearest = min(numeric, key=lambda value: abs(observed - value)) if numeric else None
        result["ligand_budget_observations"].append({
            "category": "ligand_sampling_budget", "chain": chain,
            "requested_heavy_atom_budgets": requested, "observed_heavy_atoms": observed,
            "status": "matched" if matched else "deviation" if matched is False else "distribution",
            "delta_from_nearest_budget": observed - nearest if nearest is not None else None,
            "source": source,
        })

    try:
        structure = Structure(path)
    except Exception as exc:
        check("structure", "parse", "readable structure", None, False,
              error=f"{type(exc).__name__}: {exc}")
        result["passed"] = False
        return result
    check("structure", "one_model", 1, len(structure.models), len(structure.models) == 1)
    check("structure", "unique_atom_ids", len(structure.atoms), len(structure.by_id),
          len(structure.atoms) == len(structure.by_id))
    bad_coordinates = [a.identity() for a in structure.atoms if not all(map(math.isfinite, a.xyz))]
    check("coordinates", "finite_coordinates", 0, len(bad_coordinates), not bad_coordinates,
          invalid_atoms=bad_coordinates)
    check("bond_records", "resolved_struct_conn_records", [], structure.bond_record_errors,
          not structure.bond_record_errors)
    design = descriptors(task, csv_row)
    check("metadata", "design_chain_descriptors_present", True, bool(design), bool(design))
    declared_chains = (list(task["antibody"]["chains"].values()) if task.get("format") == "antibody" else
                       [chain for item in task.get("design_chains", []) for chain in item])
    observed_chains = [item["chain"] for item in design]
    check("design_roles", "authored_design_chain_ids", sorted(declared_chains), sorted(observed_chains),
          sorted(declared_chains) == sorted(observed_chains))
    result["design_chains"] = []
    lengths = task.get("design_length", {})
    conditions = task.get("condition", {})

    for descriptor in design:
        chain, modality = descriptor["chain"], descriptor["modality"]
        atoms = structure.chain_atoms(chain)
        residue_keys = structure.chain_residues.get(chain, [])
        observed = len(residue_keys)
        heavy = sum(a.heavy for a in atoms)
        check("chain_count", f"{chain}:native_physical_residue_count",
              int(descriptor["residue_count"]), observed,
              observed == int(descriptor["residue_count"]), source="result.csv design_chains / antibody sequences")
        components = [structure.residues[key][0].component for key in residue_keys]
        info = {"chain": chain, "modality": modality, "physical_residues": observed,
                "heavy_atoms": heavy, "components": components}
        result["design_chains"].append(info)
        quantity = heavy if modality == "ligand" else observed
        allowed = lengths.get(chain)
        if isinstance(allowed, list):
            if modality == "ligand":
                ligand_budget(chain, allowed, quantity, "task.yaml design_length")
            else:
                check("authored_length", f"{chain}:task_length", allowed, quantity, quantity in allowed,
                      unit="physical_residues")
        elif allowed == "from_distribution" and modality == "ligand":
            ligand_budget(chain, allowed, quantity, "task.yaml design_length")
        if modality == "ligand":
            def ligand_count():
                expected = ligand_smiles_count(descriptor["sequence"])
                check("ligand_heavy_atoms", f"{chain}:native_smiles_heavy_atoms", expected, heavy, expected == heavy)
            attempt("ligand_heavy_atoms", f"{chain}:native_smiles_heavy_atoms", ligand_count)
            atom_ids = {a.atom_id for a in atoms if a.heavy}
            adjacency = defaultdict(set)
            for edge in structure.bonds:
                if len(edge) == 2 and edge <= atom_ids:
                    left, right = tuple(edge)
                    adjacency[left].add(right); adjacency[right].add(left)
            visited, todo = set(), list(atom_ids)[:1]
            while todo:
                current = todo.pop()
                if current not in visited:
                    visited.add(current); todo.extend(adjacency[current] - visited)
            check("ligand_graph", f"{chain}:connected_heavy_atom_graph", heavy, len(visited),
                  bool(atom_ids) and len(visited) == heavy)
        else:
            def native_sequence():
                expected = sequence_components(descriptor["sequence"], modality)
                check("native_sequence", f"{chain}:sequence_components", expected, components, expected == components)
            attempt("native_sequence", f"{chain}:sequence_components", native_sequence)

    if "joint" in lengths:
        quantities = {item["chain"]: item["heavy_atoms"] if item["modality"] == "ligand"
                      else item["physical_residues"] for item in result["design_chains"]}
        plans = lengths["joint"]
        ligand_chains = {item["chain"] for item in result["design_chains"] if item["modality"] == "ligand"}
        polymer_plans = [{chain: count for chain, count in plan.items() if chain not in ligand_chains}
                         for plan in plans]
        compatible = [plan for plan, polymers in zip(plans, polymer_plans)
                      if all(quantities.get(chain) == count for chain, count in polymers.items())]
        if any(polymer_plans):
            observed_polymers = {chain: count for chain, count in quantities.items() if chain not in ligand_chains}
            check("authored_length", "joint_polymer_plan", polymer_plans, observed_polymers, bool(compatible))
        for chain in ligand_chains:
            budgets = sorted({plan[chain] for plan in compatible if chain in plan})
            if budgets:
                ligand_budget(chain, budgets, quantities[chain], "task.yaml design_length.joint")

    modalities = {chain: value for item in task.get("design_chains", []) for chain, value in item.items()}
    for chain, sequence in conditions.get("sequence", {}).items():
        if isinstance(sequence, str):
            entries = [{"resid": index, "residue": name} for index, name in
                       enumerate(sequence_components(sequence, modalities[chain]), 1)]
            check("authored_length", f"{chain}:full_sequence_length", len(entries),
                  len(structure.chain_residues.get(chain, [])),
                  len(entries) == len(structure.chain_residues.get(chain, [])))
        else:
            entries = sequence
        for entry in entries:
            position, spelling = entry["resid"], entry["residue"]
            def identity_check():
                expected = (spelling[1:-1] if str(spelling).startswith("[") else
                            sequence_components(spelling, modalities[chain])[0] if len(spelling) == 1 else spelling)
                residue = structure.residue(chain, position)
                observed = sorted({a.component for a in residue})
                check("fixed_identity", f"{chain}{position}:task_identity", [expected], observed,
                      observed == [expected], source="task.yaml condition.sequence",
                      residue=residue[0].identity())
            attempt("fixed_identity", f"{chain}{position}:task_identity", identity_check)

    for entry in json_cell(csv_row, "fixed_restypes", []):
        chain, position = entry["chain"], entry["res_id"]
        def native_identity():
            residue = structure.residue(chain, position, native=True)
            observed = sorted({a.component for a in residue})
            check("native_fixed_identity", f"{chain}{position}:native_fixed_restype",
                  [entry["restype"]], observed, observed == [entry["restype"]],
                  source="result.csv fixed_restypes", residue=residue[0].identity())
        attempt("native_fixed_identity", f"{chain}{position}:native_fixed_restype", native_identity)

    def bond_check(declaration, index, source):
        native = source == "result.csv bond_constraints"
        left = structure.endpoint(declaration["atom1"], native=native)
        right = structure.endpoint(declaration["atom2"], native=native)
        records = structure.bonds.get(frozenset((left.atom_id, right.atom_id)), [])
        expected = ORDERS.get(str(declaration.get("order", "single")).lower(), declaration.get("order"))
        observed = sorted({item["order"] for item in records})
        check("native_bond" if native else "authored_bond", f"bond_{index}", expected, observed,
              bool(records) and observed == [expected], source=source,
              endpoint_1=left.identity(), endpoint_2=right.identity(),
              distance_A=math.dist(left.xyz, right.xyz), cif_records=records)

    for index, declaration in enumerate(conditions.get("bond", []), 1):
        attempt("authored_bond", f"bond_{index}",
                lambda d=declaration, i=index: bond_check(d, i, "task.yaml condition.bond"))
        for omitted in declaration.get("omit_atoms", []):
            def omission_check(spec=omitted):
                residue = structure.residue(spec["chain"], spec.get("resid"))
                present = [a.identity() for a in residue if a.name == spec["atom"]]
                check("omitted_atom", f"{spec['chain']}{spec.get('resid')}:{spec['atom']}", [], present,
                      not present, source="task.yaml condition.bond.omit_atoms",
                      residue=residue[0].identity())
            attempt("omitted_atom", f"bond_{index}:omit", omission_check)
    for index, declaration in enumerate(json_cell(csv_row, "bond_constraints", []), 1):
        if declaration.get("required_output", True):
            attempt("native_bond", f"bond_{index}",
                    lambda d=declaration, i=index: bond_check(d, i, "result.csv bond_constraints"))

    input_path = case / task["input"] if task.get("input") else None
    for chain, spec in conditions.get("contig", {}).items():
        def contig_check():
            source = source_structure(str(input_path.resolve()))
            authored_parts = spec["token"].split("/")
            resolved_text = csv_row.get("contig_string", "")
            resolved_parts = resolved_text.split("/") if resolved_text else []
            if resolved_parts and len(resolved_parts) != len(authored_parts):
                raise ValueError("Authored and resolved contigs have different segment counts")
            output_position = 0
            for segment, part in enumerate(authored_parts):
                gap = re.fullmatch(r"(\d+)(?:-(\d+))?", part)
                resolved_part = resolved_parts[segment] if resolved_parts else None
                if gap:
                    lower, upper = int(gap[1]), int(gap[2] or gap[1])
                    if resolved_part and resolved_part.isdigit():
                        gap_length = int(resolved_part)
                    elif lower == upper:
                        gap_length = lower
                    else:
                        raise ValueError(f"Variable contig gap {part!r} requires native contig_string")
                    check("motif_gap_length", f"{chain}:segment_{segment + 1}_gap", [lower, upper], gap_length,
                          lower <= gap_length <= upper, source="task.yaml and result.csv contig_string")
                    output_position += gap_length
                    continue
                match = re.fullmatch(r"(.+?)(\d+)(?:-(\d+))?", part)
                if match is None or part[0].isdigit():
                    raise ValueError(f"Unsupported source contig segment {part!r}")
                source_chain, start, end = match.groups()
                if resolved_part:
                    resolved = re.fullmatch(r"(.+?)(\d+)(?:-(\d+))?", resolved_part)
                    if resolved is None:
                        raise ValueError(f"Unrecognized native motif segment {resolved_part!r}")
                    resolved_chain, output_start, output_end = resolved.groups()
                    expected_span = [chain, output_position + 1, output_position + int(end or start) - int(start) + 1]
                    observed_span = [resolved_chain, int(output_start), int(output_end or output_start)]
                    check("motif_mapping", f"{chain}:segment_{segment + 1}_native_span", expected_span,
                          observed_span, expected_span == observed_span,
                          source="result.csv contig_string")
                for number in range(int(start), int(end or start) + 1):
                    output_position += 1
                    original = source_residue(source, source_chain, number)
                    output = structure.residue(chain, output_position)
                    expected = sorted({a.component for a in original})
                    observed = sorted({a.component for a in output})
                    check("motif_identity", f"{chain}{output_position}:source_{source_chain}{number}",
                          expected, observed, expected == observed,
                          source=str(input_path.relative_to(case)))
                    selection = spec.get("polymer_atom")
                    selected = None if selection is None else selection.get(f"{source_chain}{number}")
                    if selected == "tip":
                        raise ValueError("Tip-preset atom retention requires the native tip expansion")
                    expected_atoms = sorted(a.name for a in original if a.heavy and
                                            (selected is None or a.name in selected))
                    actual_atoms = {a.name for a in output if a.heavy}
                    check("motif_atoms", f"{chain}{output_position}:selected_source_atoms",
                          expected_atoms, sorted(actual_atoms.intersection(expected_atoms)),
                          set(expected_atoms) <= actual_atoms)
            observed = len(structure.chain_residues.get(chain, []))
            check("authored_length", f"{chain}:resolved_contig_length", output_position, observed,
                  observed == output_position)
            if "motif_min_length" in spec or "motif_max_length" in spec:
                lower = spec.get("motif_min_length", observed)
                upper = spec.get("motif_max_length", observed)
                check("authored_length", f"{chain}:contig_total_bounds", [lower, upper], observed,
                      lower <= observed <= upper)
        attempt("motif_mapping", f"{chain}:contig", contig_check)

    for chain in conditions.get("backbone", []):
        def backbone_count():
            source = source_structure(str(input_path.resolve()))
            expected = len(source.chain_residues.get(chain, []))
            observed = len(structure.chain_residues.get(chain, []))
            check("authored_length", f"{chain}:source_backbone_residues", expected, observed,
                  expected > 0 and observed == expected)
        attempt("authored_length", f"{chain}:source_backbone_residues", backbone_count)

    for chain, spec in conditions.get("ligand", {}).items():
        if spec.get("mode") == "ccd":
            actual = sorted({a.component for a in structure.chain_atoms(chain)})
            check("ccd_identity", f"{chain}:ccd_identity", [spec["ccd"]], actual, actual == [spec["ccd"]])
        if spec.get("mode") == "smiles":
            def fixed_smiles_count():
                expected = ligand_smiles_count(spec["smiles"])
                actual = sum(a.heavy for a in structure.chain_atoms(chain))
                check("ligand_heavy_atoms", f"{chain}:authored_smiles_heavy_atoms", expected, actual,
                      expected == actual)
            attempt("ligand_heavy_atoms", f"{chain}:authored_smiles_heavy_atoms", fixed_smiles_count)
        if spec.get("mode") == "type_bond":
            def fixed_ligand_graph():
                source = source_structure(str(input_path.resolve()))
                original = source.chain_atoms(chain)
                output = structure.chain_atoms(chain)
                expected_atoms = sorted((a.name, a.element) for a in original if a.heavy)
                observed_atoms = sorted((a.name, a.element) for a in output if a.heavy)
                check("fixed_ligand_graph", f"{chain}:source_atom_types", expected_atoms, observed_atoms,
                      expected_atoms == observed_atoms)
                def graph_signature(molecule, atoms):
                    names = {a.atom_id: a.name for a in atoms if a.heavy}
                    signature = []
                    for edge, records in molecule.bonds.items():
                        if len(edge) == 2 and edge <= names.keys():
                            signature.append((sorted(names[atom_id] for atom_id in edge),
                                              sorted({record["order"] for record in records})))
                    return sorted(signature)
                expected = graph_signature(source, original)
                observed = graph_signature(structure, output)
                check("fixed_ligand_graph", f"{chain}:source_bond_orders", expected, observed,
                      bool(expected) and expected == observed)
            attempt("fixed_ligand_graph", f"{chain}:type_bond", fixed_ligand_graph)
        if spec.get("mode") == "atom_motif":
            def ligand_motif():
                source = source_structure(str(input_path.resolve()))
                source_atoms = source.chain_atoms(chain)
                output_atoms = structure.chain_atoms(chain)
                retained_names = set(spec.get("atoms", []))
                for name in sorted(retained_names):
                    original = source._unique_atom([a for a in source_atoms if a.name == name], "source ligand motif")
                    output = structure._unique_atom([a for a in output_atoms if a.name == name], "output ligand motif")
                    check("ligand_motif_atom", f"{chain}:{name}:element", original.element,
                          output.element, original.element == output.element)
                new_atoms = [a for a in output_atoms if a.name not in retained_names and a.heavy]
                for index, attachment in enumerate(spec.get("attachments", []), 1):
                    left = structure._unique_atom([a for a in output_atoms if a.name == attachment["atom"]],
                                                  "ligand attachment motif endpoint")
                    slot = int(attachment["new_atom"])
                    if not 1 <= slot <= len(new_atoms):
                        raise ValueError(f"Ligand new-atom slot {slot} is outside {len(new_atoms)} exported new atoms")
                    right = new_atoms[slot - 1]
                    records = structure.bonds.get(frozenset((left.atom_id, right.atom_id)), [])
                    expected = attachment.get("order", "single")
                    observed = sorted({item["order"] for item in records})
                    check("ligand_attachment", f"{chain}:attachment_{index}", expected, observed,
                          bool(records) and observed == [expected],
                          source="task.yaml condition.ligand.attachments; ordered exported new atoms",
                          endpoint_1=left.identity(), endpoint_2=right.identity(), new_atom_slot=slot,
                          distance_A=math.dist(left.xyz, right.xyz), cif_records=records)
            attempt("ligand_motif", f"{chain}:atom_motif", ligand_motif)

    result["passed"] = all(item["passed"] for item in assertions)
    return result


def write_markdown(report, path):
    summary = report["summary"]
    lines = ["# Native CIF topology audit", "", f"Cases: {summary['cases']}; CIFs: {summary['files']}; "
             f"topology-passed CIFs: {summary['passed_files']}; topology-failed CIFs: {summary['failed_files']}; "
             f"ligand budget deviations: {summary['ligand_budget_deviations']}.", "",
             "Polymer lengths and fixed identities are strict assertions. Ligand design lengths specify a "
             "sampling heavy-atom budget; reconstruction can retain a connected subset. Requested and actual "
             "ligand counts are recorded separately. Fixed ligand graphs, attachment bonds, orders and omitted "
             "atoms remain strict. Distances are descriptive, with no quality cutoff.", "",
             "| Assertion category | Passed | Failed |", "| --- | ---: | ---: |"]
    for name, counts in summary["categories"].items():
        lines.append(f"| {name} | {counts['passed']} | {counts['failed']} |")
    lines += ["", "| Case | CIFs | Topology passed | Topology failed | Budget deviations |",
              "| --- | ---: | ---: | ---: | ---: |"]
    for name in sorted({row["case"] for row in report["files"]}):
        rows = [row for row in report["files"] if row["case"] == name]
        lines.append(f"| {name} | {len(rows)} | {sum(row['passed'] for row in rows)} | "
                     f"{sum(not row['passed'] for row in rows)} | "
                     f"{sum(item['status'] == 'deviation' for row in rows for item in row.get('ligand_budget_observations', []))} |")
    lines += ["", "## Topology and identity failures", ""]
    failures = [(row, item) for row in report["files"] for item in row["assertions"] if not item["passed"]]
    if not failures and all(item["passed"] for item in report["inventory_assertions"]):
        lines.append("All recorded assertions passed.")
    for row, item in failures:
        lines.append(f"- `{row['case']}/{row['filename']}` — {item['category']}: {item['assertion']}; "
                     f"expected `{json.dumps(item['expected'])}`, observed `{json.dumps(item['observed'])}`"
                     + (f"; {item['error']}" if item.get("error") else "") + ".")
    for item in report["inventory_assertions"]:
        if not item["passed"]:
            lines.append(f"- Inventory — {item['assertion']}: expected `{item['expected']}`, observed `{item['observed']}`.")
    lines += ["", "## Ligand sampling budgets", "",
              "| Case / CIF | Chain | Requested heavy-atom budget | Actual heavy atoms | Status |",
              "| --- | --- | --- | ---: | --- |"]
    for row in report["files"]:
        for item in row.get("ligand_budget_observations", []):
            lines.append(f"| {row['case']} / {row['filename']} | {item['chain']} | "
                         f"{json.dumps(item['requested_heavy_atom_budgets'])} | "
                         f"{item['observed_heavy_atoms']} | {item['status']} |")
    lines += ["", "## Explicit bond and attachment distances", "",
              "| Case / CIF | Source | Endpoint 1 | Endpoint 2 | Order | Distance (Å) |", "| --- | --- | --- | --- | --- | ---: |"]
    for row in report["files"]:
        already_shown = set()
        for item in row["assertions"]:
            if "distance_A" not in item:
                continue
            pair = tuple(sorted((item["endpoint_1"]["atom_site_id"], item["endpoint_2"]["atom_site_id"])))
            if pair in already_shown:
                continue
            already_shown.add(pair)
            def endpoint(atom):
                label = f"{atom['label_asym_id']}:{atom['label_seq_id']}:{atom['atom']}"
                auth = f"{atom['auth_asym_id']}:{atom['auth_seq_id']}"
                return f"{label} (auth {auth}, id {atom['atom_site_id']})"
            lines.append(f"| {row['case']} / {row['filename']} | {item['category']} | "
                         f"{endpoint(item['endpoint_1'])} | {endpoint(item['endpoint_2'])} | "
                         f"{item['expected']} | {item['distance_A']:.6f} |")
    lines += ["", "The JSON report retains exact atom identities, CIF records, source hashes and every assertion. "
              "The CSV contains assertions and separate ligand-budget observation rows. Input YAML, CSV and CIF files are read only.", "",
              "## Reproduce", "", "Run from the cloned Wiki root in the PartiDesign environment:", "",
              "```bash", "python assets/tools/audit_topology.py \\",
              f"  --expect-cases {summary['cases']} --expect-files {summary['files']} \\",
              "  --json topology-audit.json --csv topology-audit.csv \\",
              "  --markdown topology-audit.md", "```", "",
              "Topology, identity or inventory errors return exit 1. Ligand-budget deviations retain exit 0.", ""]
    Path(path).write_text("\n".join(lines))


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--cases", type=Path, default=Path(__file__).resolve().parents[1] / "cases")
    parser.add_argument("--case", action="append", default=[], help="Select a case ID; repeat for several")
    parser.add_argument("--expect-cases", type=int)
    parser.add_argument("--expect-files", type=int)
    parser.add_argument("--json", type=Path)
    parser.add_argument("--csv", type=Path)
    parser.add_argument("--markdown", type=Path)
    args = parser.parse_args(argv)
    folders = sorted(p for p in args.cases.iterdir()
                     if p.is_dir() and recorded_result_dir(p) is not None
                     and (not args.case or p.name in args.case))
    report = {"schema_version": 2, "script_sha256": sha256(__file__),
              "generated_at_utc": datetime.now(timezone.utc).isoformat(),
              "library_versions": {"gemmi": gemmi.__version__, "PyYAML": yaml.__version__,
                                   "RDKit": Chem.rdBase.rdkitVersion, "Python": sys.version.split()[0]},
              "distance_units": "angstrom", "distance_quality_threshold": None,
              "ligand_budget_policy": "Sampling heavy-atom budgets; count deviations are separate observations.",
              "result_layout_policy": "results/recorded/CASE_ID preferred; results/design migration fallback; archives excluded",
              "inventory_assertions": [], "cases": [], "files": []}
    report["inventory_assertions"].append({"assertion": "nonempty_case_selection", "expected": True,
        "observed": bool(folders), "passed": bool(folders)})
    if args.case:
        requested, found = sorted(set(args.case)), sorted(folder.name for folder in folders)
        report["inventory_assertions"].append({"assertion": "requested_case_ids", "expected": requested,
            "observed": found, "passed": requested == found})
    for folder in folders:
        result_dir = recorded_result_dir(folder)
        task_path, csv_path = folder / "task.yaml", result_dir / "result.csv"
        payload = yaml.safe_load(task_path.read_text())
        if len(payload) != 1:
            raise ValueError(f"{task_path}: expected exactly one task")
        task_name, task = next(iter(payload.items()))
        with csv_path.open(newline="") as stream:
            rows = list(csv.DictReader(stream))
        names = [row.get("filename", "") for row in rows]
        actual = {p.name for p in result_dir.glob("*.cif")}
        report["cases"].append({"case": folder.name, "task_name": task_name,
                                "task_sha256": sha256(task_path), "csv_sha256": sha256(csv_path),
                                "native_rows": len(rows), "result_directory": str(result_dir.relative_to(folder))})
        report["inventory_assertions"].append({"assertion": f"{folder.name}:unique_native_filenames",
            "expected": len(names), "observed": len(set(names)), "passed": len(names) == len(set(names))})
        report["inventory_assertions"].append({"assertion": f"{folder.name}:native_csv_matches_cifs",
            "expected": sorted(names), "observed": sorted(actual), "passed": set(names) == actual})
        for row in rows:
            filename = row.get("filename", "")
            path = result_dir / filename
            if not filename or Path(filename).name != filename or not path.is_file():
                report["files"].append({"case": folder.name, "filename": filename, "passed": False,
                    "assertions": [{"category": "inventory", "assertion": "native_cif_exists",
                        "expected": "existing basename CIF", "observed": filename, "passed": False}]})
            else:
                report["files"].append(audit_file(folder, task, row, path))
    for expected, observed, name in ((args.expect_cases, len(folders), "case_count"),
                                     (args.expect_files, len(report["files"]), "cif_count")):
        if expected is not None:
            report["inventory_assertions"].append({"assertion": name, "expected": expected,
                                                    "observed": observed, "passed": expected == observed})
    counts = defaultdict(Counter)
    for row in report["files"]:
        for item in row["assertions"]:
            counts[item["category"]]["passed" if item["passed"] else "failed"] += 1
    report["summary"] = {"cases": len(folders), "files": len(report["files"]),
        "passed_files": sum(row["passed"] for row in report["files"]),
        "failed_files": sum(not row["passed"] for row in report["files"]),
        "passed_assertions": sum(c["passed"] for c in counts.values()),
        "failed_assertions": sum(c["failed"] for c in counts.values()),
        "topology_failed_assertions": sum(c["failed"] for c in counts.values()),
        "topology_failed_files": sum(not row["passed"] for row in report["files"]),
        "ligand_budget_observations": sum(len(row.get("ligand_budget_observations", [])) for row in report["files"]),
        "ligand_budget_deviations": sum(item["status"] == "deviation" for row in report["files"]
                                         for item in row.get("ligand_budget_observations", [])),
        "files_with_ligand_budget_deviation": sum(any(item["status"] == "deviation" for item in
                                                    row.get("ligand_budget_observations", [])) for row in report["files"]),
        "distance_measurements": sum("distance_A" in item for row in report["files"] for item in row["assertions"]),
        "inventory_passed_assertions": sum(item["passed"] for item in report["inventory_assertions"]),
        "inventory_failed_assertions": sum(not item["passed"] for item in report["inventory_assertions"]),
        "categories": {name: {"passed": counts[name]["passed"], "failed": counts[name]["failed"]}
                       for name in sorted(counts)}}
    if args.json:
        args.json.write_text(json.dumps(report, indent=2, allow_nan=False) + "\n")
    if args.csv:
        fields = ["case", "filename", "category", "assertion", "passed", "severity", "status",
                  "expected", "observed", "delta_heavy_atoms", "endpoint_1", "endpoint_2", "distance_A", "source", "error"]
        with args.csv.open("w", newline="") as stream:
            writer = csv.DictWriter(stream, fieldnames=fields)
            writer.writeheader()
            for item in report["inventory_assertions"]:
                writer.writerow({"case": "inventory", "category": "inventory",
                    "assertion": item["assertion"], "passed": item["passed"],
                    "severity": "info" if item["passed"] else "error",
                    "expected": json.dumps(item["expected"], ensure_ascii=False, sort_keys=True),
                    "observed": json.dumps(item["observed"], ensure_ascii=False, sort_keys=True)})
            for row in report["files"]:
                for item in row["assertions"]:
                    flat = {field: item.get(field, "") for field in fields}
                    flat.update(case=row["case"], filename=row["filename"])
                    flat["severity"] = "info" if item["passed"] else "error"
                    for field in ("expected", "observed", "endpoint_1", "endpoint_2"):
                        flat[field] = json.dumps(flat[field], ensure_ascii=False, sort_keys=True)
                    writer.writerow(flat)
                for item in row.get("ligand_budget_observations", []):
                    writer.writerow({"case": row["case"], "filename": row["filename"],
                        "category": "ligand_sampling_budget", "assertion": f"{item['chain']}:sampling_budget_observation",
                        "severity": "warning" if item["status"] == "deviation" else "info", "status": item["status"],
                        "expected": json.dumps(item["requested_heavy_atom_budgets"]),
                        "observed": item["observed_heavy_atoms"], "delta_heavy_atoms": item["delta_from_nearest_budget"],
                        "source": item["source"]})
    if args.markdown:
        write_markdown(report, args.markdown)
    print(json.dumps(report["summary"], indent=2))
    return 0 if report["summary"]["failed_assertions"] == 0 and all(
        item["passed"] for item in report["inventory_assertions"]) else 1


if __name__ == "__main__":
    sys.exit(main())
