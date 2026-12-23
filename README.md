# Synthetic Digital Controller Validation

## Summary

This submission specifies a combinational, enabled AND function with an active-high reset. The 16 supplied practice vectors and three validation scenarios pass the included Python checker.

## Logic and truth table

The output is `0` whenever `reset=1`. Otherwise, `output = enable AND input_a AND input_b`. Inputs are binary (`0` or `1`). Reset is assumed synchronous/active-high in the source exercise wording; because no clock samples or state are supplied, this deliverable models the stated reset precedence as a combinational truth table and does not claim sequential timing behavior.

| reset | enable | input_a | input_b | output |
|---:|---:|---:|---:|---:|
| 0 | 0 | 0 | 0 | 0 |
| 0 | 0 | 0 | 1 | 0 |
| 0 | 0 | 1 | 0 | 0 |
| 0 | 0 | 1 | 1 | 0 |
| 0 | 1 | 0 | 0 | 0 |
| 0 | 1 | 0 | 1 | 0 |
| 0 | 1 | 1 | 0 | 0 |
| 0 | 1 | 1 | 1 | 1 |
| 1 | 0 | 0 | 0 | 0 |
| 1 | 0 | 0 | 1 | 0 |
| 1 | 0 | 1 | 0 | 0 |
| 1 | 0 | 1 | 1 | 0 |
| 1 | 1 | 0 | 0 | 0 |
| 1 | 1 | 0 | 1 | 0 |
| 1 | 1 | 1 | 0 | 0 |
| 1 | 1 | 1 | 1 | 0 |

The machine-readable truth table is `practice-data.csv`; `Logic` records the supplied row grouping and explanation.

## Validation evidence

| Test | Synthetic input | Expected | Checker observed | Result |
|---|---|---|---|---|
| T01 | reset=0, enable=1, a=1, b=1 | 1 | 1 | PASS |
| T02 | reset=0, enable=1, a=1, b blank | INVALID/ERROR | INVALID/ERROR | PASS |
| T03 | reset=0, enable=1, a=2, b=1 | CONSTRAINT VIOLATION | CONSTRAINT VIOLATION | PASS |

`validation-cases.csv` preserves the provided validation template values. The executable checks the input vectors and produces the observed results above; missing input is rejected and is never silently treated as zero. These synthetic edge cases are defined in `validate.py` because the source validation CSV records their vectors in descriptive text rather than separate input columns.

## Reproduce

Requires Python 3; no third-party packages are needed. From this directory run:

```sh
python3 validate.py
```

A successful run prints 19 PASS results (16 practice rows and 3 validation cases) and exits with status 0. A mismatch exits nonzero.

## Files and workflow

- `practice-data.csv`: supplied practice inputs and expected outputs, copied from the provided output file.
- `validation-cases.csv`: supplied three-case validation template.
- `data-dictionary.csv`: supplied field definitions.
- `validate.py`: input checking and reproducible evaluation.

The original-to-output workflow was to preserve the provided CSV contents, normalize filenames for repository use, document the logic and assumptions, and add an executable checker. All values are fictional synthetic practice data. The checker validates this specified function; it does not verify hardware, clock timing, metastability, or a real production controller.
