# JSONL Record Check

Validate newline-delimited JSON where every nonblank line must be a JSON object. Specify required fields with repeated `--required`.

```
python jsonl_check.py records.jsonl --required id --required name
python -m unittest -v
```

Uses standard-library Python 3.10+. Blank lines are ignored. Duplicate object keys (even nested), nonfinite numbers and invalid JSON are flagged. A report contains line numbers and reasons without leaking record values or malformed snippets. Missing keys are reported, but null values are valid when their keys exist. Exit codes: 0 valid, 1 invalid records, 2 input failure.

MIT licensed. Issues and contributions welcome.
