import sys
import pandas as pd
from pathlib import Path


def audit_csv(file_path: str) -> str:
    path = Path(file_path)

    if not path.exists():
        return f"ERROR: File not found: {file_path}"

    if path.suffix.lower() != ".csv":
        return "ERROR: This script only accepts .csv files."

    try:
        df = pd.read_csv(path)
    except Exception as e:
        return f"ERROR: Could not read CSV file. Details: {e}"

    row_count, column_count = df.shape
    duplicate_count = df.duplicated().sum()

    report = []
    report.append("# CSV Audit Report")
    report.append("")
    report.append(f"File: {path.name}")
    report.append(f"Rows: {row_count}")
    report.append(f"Columns: {column_count}")
    report.append(f"Duplicate rows: {duplicate_count}")
    report.append("")

    report.append("## Column Summary")
    report.append("")
    report.append("| Column | Data Type | Missing Values | Missing % | Unique Values |")
    report.append("|---|---|---:|---:|---:|")

    for col in df.columns:
        missing_count = df[col].isna().sum()
        missing_pct = round((missing_count / row_count) * 100, 2) if row_count > 0 else 0
        unique_count = df[col].nunique(dropna=True)
        dtype = str(df[col].dtype)

        report.append(
            f"| {col} | {dtype} | {missing_count} | {missing_pct}% | {unique_count} |"
        )

    report.append("")
    report.append("## Notes")
    report.append("Check columns with high missing values.")
    report.append("Review duplicate rows before analysis.")

    return "\n".join(report)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python audit_csv.py path/to/file.csv")
        sys.exit(1)

    print(audit_csv(sys.argv[1]))