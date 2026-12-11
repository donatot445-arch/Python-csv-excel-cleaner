```python
import argparse
from pathlib import Path
import pandas as pd


def load_table(file_path: Path) -> pd.DataFrame:
    """Load a CSV or Excel file into a pandas DataFrame."""
    suffix = file_path.suffix.lower()
    if suffix == ".csv":
        return pd.read_csv(file_path)
    if suffix in {".xlsx", ".xls"}:
        return pd.read_excel(file_path)
    raise ValueError(f"Unsupported file format: {suffix}. Use .csv or .xlsx.")


def clean_dataframe(df: pd.DataFrame) -> pd.DataFrame:
    """Clean column headers, strip whitespace, drop empty rows, and remove duplicates."""
    cleaned = df.copy()
    cleaned.columns = [str(col).strip().lower().replace(" ", "_") for col in cleaned.columns]
    cleaned = cleaned.dropna(how="all")

    for col in cleaned.select_dtypes(include=["object", "string"]).columns:
        cleaned[col] = cleaned[col].astype("string").str.strip()

    cleaned = cleaned.drop_duplicates().reset_index(drop=True)
    return cleaned


def save_table(df: pd.DataFrame, output_path: Path) -> None:
    """Save the cleaned DataFrame to CSV or Excel."""
    suffix = output_path.suffix.lower()
    if suffix == ".csv":
        df.to_csv(output_path, index=False)
    elif suffix in {".xlsx", ".xls"}:
        df.to_excel(output_path, index=False)
    else:
        raise ValueError(f"Unsupported output format: {suffix}. Use .csv or .xlsx.")


def main() -> None:
    parser = argparse.ArgumentParser(description="Clean and export CSV or Excel files.")
    parser.add_argument("--input", required=True, help="Path to input .csv or .xlsx file")
    parser.add_argument("--output", required=True, help="Path to output .csv or .xlsx file")
    args = parser.parse_args()

    raw_df = load_table(Path(args.input))
    clean_df = clean_dataframe(raw_df)
    save_table(clean_df, Path(args.output))

    print(f"Rows before: {len(raw_df)} | Rows after: {len(clean_df)}")
    print(f"Saved clean file to: {output_path}")


if __name__ == "__main__":
    main()
