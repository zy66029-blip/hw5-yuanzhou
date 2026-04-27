---
name: csv-audit
description: Validates CSV files, detects missing values, duplicate rows, column types, and produces a structured data quality report. Use when the user wants to inspect or audit tabular CSV data.
---

# CSV Audit Skill

## When to use this skill

Use this skill when the user:

- provides a CSV file
- wants to inspect or audit data quality
- asks about missing values or duplicate rows
- wants a structured summary of a dataset

---

## When NOT to use this skill

Do not use this skill when:

- the input is not a CSV file
- the user requests machine learning or statistical modeling
- the user wants business or domain-specific conclusions beyond data inspection

---

## Expected inputs

- A CSV file path (e.g., `sample_data.csv`)

---

## Workflow

1. Verify that the input file is a CSV file
2. Run the Python script located in `scripts/audit_csv.py`
3. Parse the script output
4. Summarize key findings:
   - row and column counts
   - missing values
   - duplicate rows
   - column data types
5. Present the results clearly without over-interpreting

---

## Script usage

```bash
python .agents/skills/csv-audit/scripts/audit_csv.py sample_data.csv

---

## Output format

The response should include:

1. Dataset overview (rows and columns)
2. Missing value summary
3. Duplicate row count
4. Column type summary
5. Suggested next steps

---

## Limitations

- This skill does not clean or modify data
- It does not perform advanced statistical analysis
- Data types are inferred and may not be perfectly accurate
- It should not be used for domain-specific conclusions