# JSONL Record Check

Run a validation pass on newline-delimited JSON before importing it into an index or data store. Every nonblank input line must be a JSON object; required keys can be supplied on the command line.

```sh
printf '{"id":1,"name":"a"}\n{"id":2}\n' > records.jsonl
python jsonl_check.py records.jsonl --required id --required name
```

The second record is missing name, so this example emits a report with valid=false and exits 1. It reports source line numbers and errors, rather than quoting complete records or invalid JSON fragments.

| Exit status | Meaning |
|---:|---|
| 0 | All inspected records valid |
| 1 | One or more invalid records found |
| 2 | CLI/input I/O error |

## What is checked

Duplicate keys are rejected even in nested objects. Nonfinite numeric values (including values overflowing float) and malformed JSON are flagged. Blank lines are ignored; null is acceptable when a required key exists.

This is a shape/key-presence check, not complete JSON Schema validation. Required keys are top-level, not dotted paths. A diagnostic can include the names of missing required fields; review it before sharing sensitive metadata.

Python 3.10+, standard library only.

```sh
python -m unittest -v
```

MIT licensed.
