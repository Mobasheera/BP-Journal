from pathlib import Path

import pandas as pd


DATA_FILE = Path(__file__).resolve().parent / "data.csv"

REQUIRED_COLUMNS = [
    "reading_id",
    "date",
    "time",
    "systolic",
    "diastolic",
    "pulse",
]

MEASUREMENT_COLUMNS = ["systolic", "diastolic", "pulse"]


def load_data(source=DATA_FILE):
    """Load blood pressure records from a CSV file."""

    df = pd.read_csv(source, dtype=str, keep_default_na=False)

    df.columns = df.columns.str.strip().str.lower()

    missing_columns = [
        column for column in REQUIRED_COLUMNS
        if column not in df.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing columns: {', '.join(missing_columns)}"
        )

    return df[REQUIRED_COLUMNS].copy()


def validate_data(df):
    """Separate valid measurements from malformed records."""

    df = df.copy()

    numeric_columns = ["reading_id"] + MEASUREMENT_COLUMNS

    for column in numeric_columns:
        df[column] = pd.to_numeric(df[column], errors="coerce")

    valid_mask = (
        df[numeric_columns].notna().all(axis=1)
        & df[numeric_columns].mod(1).eq(0).all(axis=1)
        & df[MEASUREMENT_COLUMNS].gt(0).all(axis=1)
        & ~df["reading_id"].duplicated(keep=False)
    )

    valid_data = df.loc[valid_mask].copy()
    invalid_data = df.loc[~valid_mask].copy()

    valid_data[numeric_columns] = (
        valid_data[numeric_columns].astype(int)
    )

    return valid_data, invalid_data


def calculate_statistics(df):
    """Calculate descriptive statistics for valid measurements."""

    return df[MEASUREMENT_COLUMNS].agg(
        ["mean", "min", "max"]
    ).round(1)


def find_device_range_warnings(df):
    """Flag values outside the documented device ranges."""

    warnings = df[
        ~df["systolic"].between(30, 280)
        | ~df["diastolic"].between(30, 280)
        | ~df["pulse"].between(40, 180)
    ]

    return warnings