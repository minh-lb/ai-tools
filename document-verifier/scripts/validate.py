#!/usr/bin/env python3
"""Read-only checks from an explicit JSON plan; no network or semantic validation."""
import argparse
import json
import stat
from pathlib import Path


def unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"duplicate JSON key: {key}")
        result[key] = value
    return result


def read_json(path):
    if not stat.S_ISREG(path.stat().st_mode):
        raise ValueError("expected regular JSON file")
    return json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique_object)


def inside(root, name):
    if not isinstance(name, str) or not name or Path(name).is_absolute():
        raise ValueError("expected a relative path")
    path = (root / name).resolve(strict=False)
    if not path.is_relative_to(root):
        raise ValueError("path outside authorized root")
    return path


def validate(root, plan):
    if not isinstance(plan, list) or not plan:
        raise ValueError("plan must be a non-empty list")
    ids = set()
    results = []
    for check in plan:
        if not isinstance(check, dict):
            raise ValueError("check must be an object")
        cid, kind = check.get("id"), check.get("kind")
        if not isinstance(cid, str) or not cid.strip() or cid in ids:
            raise ValueError("check IDs must be non-empty and unique")
        ids.add(cid)
        if kind not in ("local_ref", "required_fields", "unique_ids"):
            raise ValueError(f"{cid}: unsupported kind")
        if kind == "required_fields":
            fields = check.get("fields")
            if not isinstance(fields, list) or not fields or not all(isinstance(f, str) and f for f in fields):
                raise ValueError(f"{cid}: expected non-empty field names")
        if kind == "unique_ids" and (not isinstance(check.get("field"), str) or not check["field"]):
            raise ValueError(f"{cid}: expected ID field")
        status, evidence = "PASS", ""
        try:
            path = inside(root, check.get("path"))
            if kind == "local_ref":
                path.stat()
                evidence = "local path exists"
            else:
                data = read_json(path)
                if kind == "required_fields":
                    if not isinstance(data, dict):
                        status, evidence = "FAIL", "expected JSON object"
                    else:
                        missing = sorted(set(fields) - data.keys())
                        status, evidence = ("FAIL", f"missing fields: {missing}") if missing else ("PASS", "required keys present")
                else:
                    field = check["field"]
                    if not isinstance(data, list):
                        status, evidence = "FAIL", "expected JSON array"
                    else:
                        seen = set()
                        invalid, duplicates = [], []
                        for index, row in enumerate(data):
                            value = row.get(field) if isinstance(row, dict) else None
                            if not isinstance(value, str) or not value.strip():
                                invalid.append(index)
                            elif value in seen:
                                duplicates.append(index)
                            else:
                                seen.add(value)
                        status = "FAIL" if invalid or duplicates else "PASS"
                        evidence = f"invalid ID indices: {invalid}; duplicate ID indices: {duplicates}"
        except FileNotFoundError:
            status = "FAIL" if kind == "local_ref" else "UNVERIFIED"
            evidence = "local path not found"
        except (OSError, ValueError, RuntimeError) as exc:
            status, evidence = "UNVERIFIED", f"{type(exc).__name__}: {exc}"
        results.append({"id": cid, "kind": kind, "path": check.get("path"), "status": status, "evidence": evidence})
    return results


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, required=True)
    parser.add_argument("--plan", type=Path, required=True)
    args = parser.parse_args()
    try:
        root = args.root.resolve(strict=True)
        if not root.is_dir():
            raise ValueError("root must be a directory")
        results = validate(root, read_json(args.plan))
    except (OSError, ValueError, RuntimeError) as exc:
        parser.error(str(exc))
    print(json.dumps(results, ensure_ascii=False, indent=2))
    return 1 if any(row["status"] != "PASS" for row in results) else 0


if __name__ == "__main__":
    raise SystemExit(main())
