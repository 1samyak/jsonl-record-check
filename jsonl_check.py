"""Validate JSON Lines objects using only the Python standard library."""
import argparse
import json


def unique_dict(pairs):
    out = {}
    for k, v in pairs:
        if k in out:
            raise ValueError("duplicate object key")
        out[k] = v
    return out


def reject_constant(_):
    raise ValueError("nonfinite number")


def finite_float(value):
    import math
    result = float(value)
    if not math.isfinite(result):
        raise ValueError("nonfinite number")
    return result


def validate(lines, required=()):
    errors = []
    records = 0
    keys = set(required)
    for number, line in enumerate(lines, 1):
        if not line.strip():
            continue
        records += 1
        try:
            item = json.loads(line, object_pairs_hook=unique_dict, parse_constant=reject_constant, parse_float=finite_float)
            if not isinstance(item, dict):
                raise ValueError("expected object")
            missing = sorted(keys - item.keys())
            if missing:
                raise ValueError("missing required keys: " + ", ".join(missing))
        except json.JSONDecodeError:
            errors.append({"line": number, "message": "invalid JSON"})
        except (ValueError, RecursionError) as exc:
            errors.append({"line": number, "message": str(exc)})
    return {"records_checked": records, "valid": not errors, "errors": errors}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("file")
    p.add_argument("--required", action="append", default=[])
    args = p.parse_args()
    try:
        with open(args.file, encoding="utf-8-sig") as f:
            result = validate(f, args.required)
    except OSError as exc:
        p.error(str(exc))
    print(json.dumps(result, indent=2))
    return int(not result["valid"])


if __name__ == "__main__":
    raise SystemExit(main())
