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

from shutil import copyfile


PRIVATE_DATA_FILE = (
    Path(__file__).resolve().parent
    / "private_data"
    / "records.csv"
)


def initialize_storage():
    """Create a private working copy of the original dataset."""

    PRIVATE_DATA_FILE.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    if not PRIVATE_DATA_FILE.exists():
        copyfile(DATA_FILE, PRIVATE_DATA_FILE)


def save_data(df):
    """Save records to private local storage."""

    PRIVATE_DATA_FILE.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    temporary_file = PRIVATE_DATA_FILE.with_suffix(".tmp")

    df[REQUIRED_COLUMNS].to_csv(
        temporary_file,
        index=False
    )

    temporary_file.replace(PRIVATE_DATA_FILE)


def add_reading(df, date, time, systolic, diastolic, pulse):
    """Add a new measurement without changing existing records."""

    existing_ids = pd.to_numeric(
        df["reading_id"],
        errors="coerce"
    ).dropna()

    new_id = (
        min(0, int(existing_ids.min()) - 1)
        if not existing_ids.empty
        else 0
    )

    new_record = pd.DataFrame([{
        "reading_id": new_id,
        "date": str(date) if date else "",
        "time": str(time) if time else "",
        "systolic": systolic,
        "diastolic": diastolic,
        "pulse": pulse,
    }])

    updated_data = pd.concat(
        [new_record, df],
        ignore_index=True
    )

    save_data(updated_data)


def filter_by_date(df, start_date, end_date):
    """Return records within a verified measurement date range."""

    dates = pd.to_datetime(
        df["date"],
        format="%Y-%m-%d",
        errors="coerce"
    )

    mask = dates.between(
        pd.Timestamp(start_date),
        pd.Timestamp(end_date)
    )

    return df.loc[mask].copy()


def calculate_monthly_statistics(df):
    """Calculate monthly averages using dated records only."""

    monthly_data = df.copy()

    monthly_data["date"] = pd.to_datetime(
        monthly_data["date"],
        format="%Y-%m-%d",
        errors="coerce"
    )

    monthly_data = monthly_data.dropna(
        subset=["date"]
    )

    monthly_data["month"] = (
        monthly_data["date"].dt.to_period("M").astype(str)
    )

    return monthly_data.groupby("month").agg(
        readings=("systolic", "count"),
        systolic=("systolic", "mean"),
        diastolic=("diastolic", "mean"),
        pulse=("pulse", "mean")
    ).round(1).reset_index()