#!/usr/bin/env python3
"""Prepare an unchanged recorded Wiki result as a native validation run.

Run from a case directory, with PyYAML available in the PartiDesign environment::

    python ../../tools/prepare_results.py --case . [--out results/reusable]

The immutable input is results/recorded/CASE_ID/.  The output is a new run
directory containing CASE_ID/result.csv, regular copies of the recorded
structures and native metadata, and a one-task resolved_config.yaml.  Only
source paths are rebound; this is validation/reuse metadata, not a request to
generate again.  Re-run the helper with a new --out after moving a bundle.
Neither generation nor chemistry inference is performed by this script.
"""

from __future__ import annotations

import argparse
from collections.abc import Mapping
from copy import deepcopy
import csv
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import stat
import sys
import tempfile

try:
    import yaml
except ImportError:
    raise SystemExit("PyYAML is required; use the existing PartiDesign Python environment.")


class PreparationError(ValueError):
    """The recorded bundle cannot be rebound without changing its facts."""


_ID = re.compile(r"^[A-Za-z0-9_-]+$")
_PATH_MARKER = "<local-source-path>"
_POINTER_FIELDS = ("_pipeline_metadata", "_antibody_context_path")


def _hash(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def _inside(path: Path, root: Path) -> bool:
    return path == root or root in path.parents


def _yaml(path: Path) -> dict:
    try:
        document = yaml.safe_load(path.read_text(encoding="utf-8"))
    except (OSError, yaml.YAMLError) as exc:
        raise PreparationError(f"cannot read YAML {path}: {exc}") from exc
    if not isinstance(document, dict):
        raise PreparationError(f"YAML must contain a mapping: {path}")
    return document


def _scaffold_paths(source, prefix):
    if isinstance(source, Mapping):
        if "path" in source:
            yield (*prefix, "path")
        elif "scaffold" in source:
            yield from _scaffold_paths(source["scaffold"], (*prefix, "scaffold"))
    elif isinstance(source, list):
        for index, item in enumerate(source):
            yield from _scaffold_paths(item, (*prefix, index))


def _path_fields(task: Mapping):
    if "input" in task:
        yield ("input",)
    for owner, keys in (("antigen", ("input",)),
                        ("partial", ("reference", "result_csv"))):
        section = task.get(owner)
        if isinstance(section, Mapping):
            for key in keys:
                if key in section:
                    yield (owner, key)
    antibody = task.get("antibody")
    if isinstance(antibody, Mapping) and "scaffold" in antibody:
        yield from _scaffold_paths(antibody["scaffold"], ("antibody", "scaffold"))


def _get(document, keys):
    for key in keys:
        document = document[key]
    return document


def _set(document, keys, value):
    for key in keys[:-1]:
        document = document[key]
    document[keys[-1]] = value


def _field(keys) -> str:
    return ".".join(map(str, keys))


def _removal(value) -> list:
    if value is None:
        return ["CYS"]
    if not isinstance(value, list) or any(not isinstance(item, str) or not item.strip() for item in value):
        raise PreparationError("rm_token_type must be null or a list of token names")
    return list(dict.fromkeys(item.strip().upper() for item in value))


def _scientific(task: Mapping, global_removal=None) -> dict:
    """Compare effective native authoring, excluding only relocatable paths.

    These scalar defaults and the global removal precedence are taken from
    the native task parser.  Nested scientific authoring remains exact;
    the helper does not reinterpret contigs, motifs, bonds, or chemistry.
    """
    result = deepcopy(dict(task))
    defaults = {"format": "normal", "input": None, "condition": {},
                "hotspot": None, "crop": None, "score": False,
                "postprocess": False, "override": True, "cyclic_offset": False}
    for key, value in defaults.items():
        result.setdefault(key, value)
    if result["condition"] is None:
        result["condition"] = {}
    result["rm_token_type"] = _removal(
        global_removal if global_removal is not None else result.get("rm_token_type"))
    for keys in _path_fields(result):
        value = _get(result, keys)
        if value is not None:
            if not isinstance(value, str) or not value.strip():
                raise PreparationError(f"{_field(keys)} must be a nonempty local path or null")
            _set(result, keys, _PATH_MARKER)
    return result


def _differences(left, right, prefix="task") -> list[str]:
    if isinstance(left, Mapping) and isinstance(right, Mapping):
        result = []
        for key in sorted(set(left) | set(right), key=str):
            path = f"{prefix}.{key}"
            if key not in left or key not in right:
                result.append(path)
            else:
                result.extend(_differences(left[key], right[key], path))
        return result
    if isinstance(left, list) and isinstance(right, list):
        if len(left) != len(right):
            return [prefix]
        return [path for index, (a, b) in enumerate(zip(left, right))
                for path in _differences(a, b, f"{prefix}[{index}]")]
    # Keep bool distinct from numeric values in a closed native task.
    return [] if type(left) is type(right) and left == right else [prefix]


def _local_source(value, case: Path, where: str) -> Path:
    if not isinstance(value, str) or not value.strip() or "://" in value:
        raise PreparationError(f"{where} must name a local file")
    raw = Path(value).expanduser()
    path = (raw if raw.is_absolute() else case / raw).resolve()
    if not _inside(path, case) or not path.is_file():
        raise PreparationError(f"{where} must resolve to an existing file inside the case: {path}")
    return path


def _recorded_source(value, snapshot: Mapping) -> tuple[Path | None, str]:
    """Use available old bytes only; an unavailable old path is never guessed.

    A tasks_file-parent candidate is explicitly labelled as a candidate:
    native relative paths belong to the original invocation cwd, which is
    not saved separately.  It is useful extra evidence when those old bytes
    remain available, not a prerequisite for an exported/moved bundle.
    """
    raw = Path(value).expanduser()
    if raw.is_absolute():
        return (raw.resolve(), "recorded absolute path") if raw.is_file() else (None, "unavailable")
    tasks_file = snapshot.get("tasks_file")
    if isinstance(tasks_file, str) and Path(tasks_file).is_absolute():
        candidate = (Path(tasks_file).parent / raw).resolve()
        if candidate.is_file():
            return candidate, "existing recorded tasks_file-parent candidate"
    return None, "unavailable; local source hash recorded without an independent old-byte comparison"


def _source_bindings(public: Mapping, original: Mapping, snapshot: Mapping, case: Path):
    rebound = deepcopy(dict(original))
    evidence = []
    for keys in _path_fields(public):
        value = _get(public, keys)
        if value is None:
            continue
        where = _field(keys)
        local = _local_source(value, case, where)
        digest = _hash(local)
        old, method = _recorded_source(_get(original, keys), snapshot)
        old_hash = None if old is None else _hash(old)
        if old_hash is not None and old_hash != digest:
            raise PreparationError(f"source bytes disagree with the available recorded source for {where}")
        _set(rebound, keys, str(local))
        evidence.append({"field": where, "public_path": value,
                         "recorded_path": _get(original, keys),
                         "bound_path": str(local), "sha256": digest,
                         "old_byte_check": method, "old_sha256": old_hash})
        if keys[-1] == "path" and keys[:2] == ("antibody", "scaffold"):
            scaffold = _yaml(local)
            cif = scaffold.get("path")
            if not isinstance(cif, str) or "://" in cif:
                raise PreparationError(f"custom scaffold YAML needs its native local CIF path: {local}")
            dependency = (local.parent / cif).resolve()
            if not _inside(dependency, case) or not dependency.is_file():
                raise PreparationError(f"custom scaffold CIF must remain inside the case: {dependency}")
            evidence.append({"field": where + " (scaffold YAML CIF dependency)",
                             "bound_path": str(dependency), "sha256": _hash(dependency)})
    return rebound, evidence


def _csv(path: Path, recorded: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8") as stream:
        reader = csv.DictReader(stream)
        if not reader.fieldnames or "filename" not in reader.fieldnames:
            raise PreparationError("recorded result.csv requires a filename column")
        if len(reader.fieldnames) != len(set(reader.fieldnames)):
            raise PreparationError("recorded result.csv has duplicate column names")
        if "_pipeline_metadata" in reader.fieldnames:
            raise PreparationError("result.csv contains _pipeline_metadata; use raw generation results, not pipeline provenance")
        rows, seen = [], set()
        for index, row in enumerate(reader, 2):
            if None in row or any(value is None for value in row.values()):
                raise PreparationError(f"malformed result.csv row {index}")
            for key in _POINTER_FIELDS:
                if row.get(key, "").strip():
                    raise PreparationError(f"result.csv row {index} contains {key}; external provenance must be packaged explicitly")
            filename = row["filename"].strip()
            raw = Path(filename)
            source = (recorded / raw).resolve()
            if (not filename or raw.is_absolute() or ".." in raw.parts
                    or not _inside(source, recorded) or source.suffix.lower() != ".cif"
                    or not source.is_file() or any(part in {"validate", "original"} for part in raw.parts)):
                raise PreparationError(f"result.csv row {index} must name an existing relative CIF inside the recorded task")
            if raw.stem in seen:
                raise PreparationError(f"duplicate sample identity in result.csv: {raw.stem}")
            seen.add(raw.stem)
            rows.append(row)
    if not rows:
        raise PreparationError("recorded result.csv has no samples")
    return rows


def _files(recorded: Path) -> list[Path]:
    files = []
    for path in sorted(recorded.rglob("*")):
        mode = path.lstat().st_mode
        if stat.S_ISLNK(mode) or not (stat.S_ISDIR(mode) or stat.S_ISREG(mode)):
            raise PreparationError(f"recorded bundle must contain regular files/directories, not links or special files: {path}")
        if stat.S_ISREG(mode):
            # A raw antibody native ledger may supply validation fields that
            # are intentionally absent from the public antibody CSV.
            if path.suffix == ".json" and ".work" in path.relative_to(recorded).parts:
                try:
                    document = json.loads(path.read_text(encoding="utf-8"))
                except (OSError, ValueError) as exc:
                    raise PreparationError(f"invalid native JSON metadata: {path}") from exc
                if isinstance(document, Mapping) and any(document.get(key) for key in _POINTER_FIELDS):
                    raise PreparationError(f"native metadata contains an external provenance pointer: {path}")
            files.append(path)
    return files


def _checksum_manifests(case: Path, recorded: Path) -> list[dict]:
    checked = []
    for manifest in (case / "SHA256SUMS", recorded / "SHA256SUMS"):
        if not manifest.exists():
            continue
        for number, line in enumerate(manifest.read_text(encoding="utf-8").splitlines(), 1):
            if not line.strip() or line.lstrip().startswith("#"):
                continue
            match = re.fullmatch(r"([0-9a-fA-F]{64}) [ *](.+)", line)
            if match is None:
                raise PreparationError(f"invalid SHA256SUMS line {manifest}:{number}")
            raw = Path(match[2])
            path = (manifest.parent / raw).resolve()
            if raw.is_absolute() or not _inside(path, case) or not path.is_file():
                raise PreparationError(f"SHA256SUMS entry must name an existing case file: {manifest}:{number}")
            actual = _hash(path)
            if actual != match[1].lower():
                raise PreparationError(f"SHA256SUMS mismatch: {path}")
            checked.append({"manifest": str(manifest.relative_to(case)),
                            "path": str(path.relative_to(case)), "sha256": actual})
    return checked


def prepare(case_path: Path, output_path: Path) -> tuple[Path, int]:
    case = case_path.expanduser().resolve()
    name = case.name
    if not case.is_dir() or not _ID.fullmatch(name):
        raise PreparationError("--case must be an existing directory named with the native task ID")
    public_path = case / "task.yaml"
    public_document = _yaml(public_path)
    if list(public_document) != [name] or not isinstance(public_document[name], Mapping):
        raise PreparationError("task.yaml must contain exactly the task whose ID matches the case directory")
    recorded = case / "results" / "recorded" / name
    if not recorded.is_dir() or not _inside(recorded.resolve(), case):
        raise PreparationError(f"missing native recorded task leaf: {recorded}")
    snapshot_path = recorded / "resolved_config.yaml"
    snapshot = _yaml(snapshot_path)
    tasks = snapshot.get("tasks")
    if not isinstance(tasks, Mapping) or not isinstance(tasks.get(name), Mapping):
        raise PreparationError(f"recorded snapshot has no task matching the recorded leaf {name!r}")
    selected = snapshot.get("task_names")
    if selected is not None and (not isinstance(selected, list) or name not in selected):
        raise PreparationError(f"recorded task {name!r} was not selected in its original snapshot")
    output_raw = output_path.expanduser()
    output_raw = output_raw if output_raw.is_absolute() else case / output_raw
    if output_raw.is_symlink():
        raise PreparationError("--out cannot be a symlink")
    output = output_raw.resolve()
    if (_inside(output, (case / "results" / "recorded").resolve())
            or _inside(output, recorded.resolve())
            or _inside(recorded.resolve(), output) or _inside(case, output)):
        raise PreparationError("--out must be a separate derived run, outside the recorded results")
    if output.exists() and (not output.is_dir() or any(output.iterdir())):
        raise PreparationError(f"derived output must be new or empty; choose a new --out: {output}")
    public = public_document[name]
    original = tasks[name]
    differences = _differences(_scientific(public), _scientific(original, snapshot.get("rm_token_type")))
    if differences:
        raise PreparationError("public task disagrees with recorded scientific authoring at: " + ", ".join(differences[:12]))
    rebound, bindings = _source_bindings(public, original, snapshot, case)
    rows = _csv(recorded / "result.csv", recorded)
    files = _files(recorded)
    checksums = _checksum_manifests(case, recorded)
    for binding in bindings:
        if _inside(Path(binding["bound_path"]), output):
            raise PreparationError("--out overlaps a required authored source")
    original_hashes = {str(path.relative_to(recorded)): _hash(path) for path in files}
    public_hash = _hash(public_path)
    derived = deepcopy(snapshot)
    derived["tasks"] = {name: rebound}
    derived["task_names"] = [name]
    # A resolved snapshot is self-contained; do not point its loader back to
    # a machine-specific multi-task authoring file.
    derived["tasks_file"] = None
    output.parent.mkdir(parents=True, exist_ok=True)
    staging = Path(tempfile.mkdtemp(prefix=f".{output.name}.prepare-", dir=output.parent))
    try:
        leaf = staging / name
        leaf.mkdir()
        copied = {}
        for source in files:
            relative = source.relative_to(recorded)
            if relative in (Path("resolved_config.yaml"), Path("SHA256SUMS")):
                continue
            destination = leaf / relative
            destination.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(source, destination)
            digest = _hash(destination)
            if digest != original_hashes[str(relative)]:
                raise PreparationError(f"copy bytes changed: {relative}")
            copied[str(relative)] = digest
        rebound_path = leaf / "resolved_config.yaml"
        rebound_path.write_text(yaml.safe_dump(derived, sort_keys=False, allow_unicode=True), encoding="utf-8")
        # Refuse publication if any original or source changed during copying.
        if _hash(public_path) != public_hash or any(_hash(recorded / key) != value for key, value in original_hashes.items()):
            raise PreparationError("recorded files or public task changed during preparation")
        if any(_hash(Path(item["bound_path"])) != item["sha256"] for item in bindings):
            raise PreparationError("an authored source changed during preparation")
        receipt = {"task_id": name,
                   "purpose": "derived native validation/reuse run; no generation or chemistry inference",
                   "recorded_task": os.path.relpath(recorded, output / name),
                   "public_task_sha256": public_hash,
                   "recorded_files_sha256": original_hashes,
                   "copied_files_sha256": copied,
                   "derived_snapshot_sha256": _hash(rebound_path),
                   "source_bindings": bindings, "verified_checksum_entries": checksums,
                   "root_metadata": "original root settings retained; tasks narrowed, task_names selected, tasks_file cleared",
                   "portability": "paths bind this current case location; rerun into a new --out after moving the case"}
        (leaf / "prepare_results_receipt.json").write_text(json.dumps(receipt, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        # rename() cannot replace a nonempty directory; a concurrent writer
        # therefore remains protected even after the initial emptiness check.
        staging.rename(output)
    finally:
        if staging.exists():
            shutil.rmtree(staging)
    return output, len(rows)


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--case", type=Path, required=True, help="case directory containing task.yaml and results/recorded/CASE_ID")
    parser.add_argument("--out", type=Path, default=Path("results/reusable"), help="new or empty derived run directory, relative to --case (default: results/reusable)")
    args = parser.parse_args(argv)
    try:
        output, count = prepare(args.case, args.out)
    except (PreparationError, OSError) as exc:
        parser.exit(2, f"prepare_results: {exc}\n")
    print(f"Prepared {count} unchanged result rows in {output / args.case.expanduser().resolve().name}")
    print(f"Native run: {output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
