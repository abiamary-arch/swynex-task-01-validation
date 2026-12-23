# Synthetic Digital Controller Validation

## Summary

This submission specifies a combinational, enabled AND function with an active-high reset. The 16 supplied practice vectors and three validation scenarios pass the included Jupyter notebook.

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

`validation-cases.csv` preserves the provided validation template values; `validation-template.csv` is the matching filename used by the supplied notebook. The notebook imports both CSV files, checks the practice data, evaluates the three synthetic vectors, and compares the outputs with the expected results. Missing input is rejected and is never silently treated as zero. The synthetic edge vectors are defined in the notebook because the source validation CSV records them in descriptive text rather than separate input columns.

## Reproduce

Open `validate.ipynb` in Jupyter Notebook, JupyterLab, or Google Colab and run all cells. It requires Python 3 and pandas. The final cell reports 19/19 checks passed and raises an error if any case fails.

## How the notebook code works

The notebook contains four cells, run from top to bottom:

1. **Import data.** The first cell imports pandas and loads `practice-data.csv` and `validation-template.csv`. It keeps case IDs as text and changes blank validation fields to empty strings.
2. **Evaluate practice rows.** `check_output()` rejects missing inputs, converts present inputs to integers, and rejects values outside `0` and `1`. It returns `0` when reset is active; otherwise it calculates `enable AND input_a AND input_b`. The cell applies this function to each practice row, compares the result with `expected_output`, and labels each row PASS or FAIL.
3. **Evaluate the three validation cases.** The notebook defines synthetic input vectors for a normal case, a blank `input_b`, and an invalid `input_a=2`. It calculates each observed result. `expected_category()` shortens the longer expected descriptions in the CSV to the result labels `INVALID/ERROR` and `CONSTRAINT VIOLATION`, so the comparison uses consistent text. The cell then assigns PASS or FAIL for each validation case.
4. **Summarize results.** The last cell adds the passing practice and validation rows, prints the total, and raises an assertion if the count is below the total.

The PASS labels come from comparing computed observations with expected values. The notebook does not use the CSV's pre-filled `pass_fail` text as the verification result.

## Files and workflow

- `practice-data.csv`: supplied practice inputs and expected outputs, copied from the provided output file.
- `validation-cases.csv`: supplied three-case validation template.
- `data-dictionary.csv`: supplied field definitions.
- `validate.ipynb`: CSV imports, logic check, three validation cases, and pass/fail output.

The original-to-output workflow was to preserve the provided CSV contents, normalize filenames for repository use, document the logic and assumptions, and add a reproducible validation notebook. All values are fictional synthetic practice data. The checker validates this specified function; it does not verify hardware, clock timing, metastability, or a real production controller.
