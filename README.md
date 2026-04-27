# HW5: Reusable AI Skill - CSV Audit

## Overview

This project implements a reusable AI skill called **csv-audit**.  
The skill analyzes CSV files and generates a structured data quality report.

It combines natural language instructions (SKILL.md) with a deterministic Python script to ensure accurate and reliable results.

---

## What this skill does

The csv-audit skill:

- Reads a CSV file
- Counts rows and columns
- Detects duplicate rows
- Identifies missing values for each column
- Calculates missing value percentages
- Determines column data types
- Counts unique values per column
- Outputs a structured data quality report

---

## Why I chose this skill

CSV data inspection is a common task in data analysis and research workflows.  
While a language model can describe data quality concepts, it cannot reliably compute exact statistics.

This skill demonstrates how to combine:

- AI reasoning (instructions in SKILL.md)
- deterministic computation (Python script)

to create a reusable and reliable capability.

---

## Project structure

- `hw5-yuanzhou/`
  - `.agents/`
    - `skills/`
      - `csv-audit/`
        - `SKILL.md`
        - `scripts/`
          - `audit_csv.py`
  - `sample_data.csv`
  - `README.md`

## Video demo

Paste your video link here: