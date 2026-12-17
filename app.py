from datetime import datetime
from pathlib import Path
from report_generator import generate_pdf

import base64
import pandas as pd
import streamlit as st
import plotly.express as px

from data_manager import (
    PRIVATE_DATA_FILE,
    initialize_storage,
    load_data,
    save_data,
    validate_data,
    add_reading,
    calculate_statistics,
    find_device_range_warnings,
    filter_by_date,
    calculate_monthly_statistics,
)


ASSETS = Path(__file__).resolve().parent / "assets"

st.set_page_config(
    page_title="BP Journal",
    page_icon=str(ASSETS / "favicon.png"),
    layout="wide",
)

logo_path = ASSETS / "bp-journal-dark.svg"

logo_base64 = base64.b64encode(
    logo_path.read_bytes()
).decode("utf-8")

st.markdown(
    f"""
    <div style="
        display: flex;
        align-items: center;
        gap: 16px;
        margin-bottom: 8px;
    ">
        <img
            src="data:image/svg+xml;base64,{logo_base64}"
            alt="BP Journal logo"
            style="width: 64px; height: 64px;"
        />
        <h1 style="margin: 0; padding: 0;">
            BP Journal
        </h1>
    </div>
    """,
    unsafe_allow_html=True,
)

st.caption(
    "Home Blood Pressure Tracking, Analytics and Reporting"
)


# Initialize private storage
try:
    initialize_storage()
    raw_data = load_data(PRIVATE_DATA_FILE)
    df, invalid_data = validate_data(raw_data)

except (OSError, ValueError) as error:
    st.error(f"Unable to load records: {error}")
    st.stop()


# Sidebar
st.sidebar.title("BP Journal")

st.sidebar.header("Add New Reading")

now = datetime.now()

with st.sidebar.form("add_reading_form"):

    reading_date = st.date_input(
        "Measurement date",
        value=now.date(),
        max_value=now.date(),
    )

    reading_time = st.time_input(
        "Measurement time",
        value=now.time().replace(second=0, microsecond=0)
    )

    systolic = st.number_input(
        "Systolic (mmHg)",
        min_value=1,
        value=None,
        step=1,
    )

    diastolic = st.number_input(
        "Diastolic (mmHg)",
        min_value=1,
        value=None,
        step=1,
    )

    pulse = st.number_input(
        "Pulse (bpm)",
        min_value=1,
        value=None,
        step=1,
    )

    confirm_reading = st.checkbox(
        "I have verified these values against the monitor."
    )

    submitted = st.form_submit_button("Save Reading")

    if submitted:

        if None in (systolic, diastolic, pulse):
            st.error("Enter all three measurements.")

        elif not confirm_reading:
            st.error("Please verify the entered measurements.")

        else:
            try:
                add_reading(
                    raw_data,
                    reading_date,
                    reading_time,
                    systolic,
                    diastolic,
                    pulse,
                )

                st.session_state["saved"] = True
                st.rerun()

            except OSError as error:
                st.error(f"Unable to save: {error}")


if st.session_state.pop("saved", False):
    st.success("Reading saved successfully.")


# CSV import
st.sidebar.divider()
st.sidebar.header("Import Records")

uploaded_file = st.sidebar.file_uploader(
    "Select a compatible CSV file",
    type=["csv"]
)

st.sidebar.caption(
    "Import replaces the local working dataset. "
    "The original assignment dataset remains unchanged."
)

if uploaded_file is not None:

    try:
        imported_data = load_data(uploaded_file)
        imported_valid, imported_invalid = validate_data(
            imported_data
        )

        st.sidebar.write(
            f"Valid records: {len(imported_valid)}"
        )

        if not imported_invalid.empty:
            st.sidebar.warning(
                f"Malformed records: {len(imported_invalid)}"
            )

        confirm_import = st.sidebar.checkbox(
            "Replace my current local records"
        )

        if st.sidebar.button(
            "Import CSV",
            disabled=(
                not confirm_import
                or not imported_invalid.empty
                or imported_valid.empty
            )
        ):
            save_data(imported_valid)
            st.session_state["imported"] = True
            st.rerun()

    except (OSError, ValueError) as error:
        st.sidebar.error(str(error))


if st.session_state.pop("imported", False):
    st.success("CSV imported successfully.")


# CSV export
st.sidebar.divider()
st.sidebar.header("Export Records")

st.sidebar.download_button(
    label="Download All Records",
    data=raw_data.to_csv(index=False).encode("utf-8"),
    file_name="bp-journal-records.csv",
    mime="text/csv",
)


# Data quality
if not invalid_data.empty:

    st.warning(
        f"{len(invalid_data)} malformed records "
        "were excluded from analysis."
    )

    with st.expander("View malformed records"):
        st.dataframe(invalid_data)


if df.empty:
    st.warning("No valid measurements available.")
    st.stop()


device_warnings = find_device_range_warnings(df)

if not device_warnings.empty:

    st.warning(
        "Some readings are outside the documented device "
        "measurement ranges. Verify these entries."
    )

    with st.expander("View flagged readings"):
        st.dataframe(device_warnings)


# Date filtering
st.sidebar.divider()
st.sidebar.header("Filter Records")

parsed_dates = pd.to_datetime(
    df["date"],
    format="%Y-%m-%d",
    errors="coerce"
)

dated_count = int(parsed_dates.notna().sum())
undated_count = int(parsed_dates.isna().sum())

filter_mode = st.sidebar.radio(
    "Display",
    [
        "All readings",
        "Dated readings",
        "Undated readings",
    ]
)

if filter_mode == "Dated readings":

    if dated_count > 0:

        start_date = st.sidebar.date_input(
            "Start date",
            value=parsed_dates.min().date()
        )

        end_date = st.sidebar.date_input(
            "End date",
            value=parsed_dates.max().date()
        )

        if start_date > end_date:
            st.error("Start date must precede end date.")
            st.stop()

        df = filter_by_date(df, start_date, end_date)

    else:
        st.info("No readings with valid dates are available.")
        st.stop()

elif filter_mode == "Undated readings":

    df = df.loc[parsed_dates.isna()].copy()


if df.empty:
    st.info("No readings match the selected filters.")
    st.stop()


# Overview
st.divider()
st.header("Overview")

statistics = calculate_statistics(df)

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Readings", len(df))

col2.metric(
    "Average Systolic",
    f"{statistics.loc['mean', 'systolic']:.1f} mmHg"
)

col3.metric(
    "Average Diastolic",
    f"{statistics.loc['mean', 'diastolic']:.1f} mmHg"
)

col4.metric(
    "Average Pulse",
    f"{statistics.loc['mean', 'pulse']:.1f} bpm"
)

st.caption(
    f"Full dataset: {dated_count} dated readings | "
    f"{undated_count} undated readings"
)


# Statistical summary
st.divider()
st.header("Statistical Summary")

st.dataframe(
    statistics.rename(
        index={
            "mean": "Average",
            "min": "Minimum",
            "max": "Maximum",
        },
        columns={
            "systolic": "Systolic (mmHg)",
            "diastolic": "Diastolic (mmHg)",
            "pulse": "Pulse (bpm)",
        }
    )
)


# Measurement sequence
trend_data = df.sort_values(
    "reading_id",
    ascending=False
).copy()

trend_data["sequence"] = range(
    1, len(trend_data) + 1
)


# BP trends
st.header("Blood Pressure Trends")

bp_chart = px.line(
    trend_data,
    x="sequence",
    y=["systolic", "diastolic"],
    markers=True,
    labels={
        "sequence": "Record Sequence",
        "value": "Blood Pressure (mmHg)",
        "variable": "Measurement",
    }
)

st.plotly_chart(bp_chart)


# Pulse trends
st.header("Pulse Rate Trends")

pulse_chart = px.line(
    trend_data,
    x="sequence",
    y="pulse",
    markers=True,
    labels={
        "sequence": "Record Sequence",
        "pulse": "Pulse Rate (bpm)",
    }
)

st.plotly_chart(pulse_chart)

st.caption(
    "Graphs follow record sequence. Equal spacing between "
    "points does not indicate equal measurement intervals."
)


# Monthly analysis
st.divider()
st.header("Monthly Comparison")

monthly_data = calculate_monthly_statistics(df)

if monthly_data.empty:

    st.info(
        "Monthly comparison requires readings with "
        "verified measurement dates."
    )

else:

    st.dataframe(monthly_data, hide_index=True)

    monthly_chart = px.bar(
        monthly_data,
        x="month",
        y=["systolic", "diastolic"],
        barmode="group",
        labels={
            "month": "Month",
            "value": "Average Blood Pressure (mmHg)",
            "variable": "Measurement",
        }
    )

    st.plotly_chart(monthly_chart)

    st.caption(
        "Monthly averages exclude undated records. "
        "Consider the number of readings in each month "
        "when comparing averages."
    )


# Measurement history
st.divider()
st.header("Measurement History")

display_data = df.sort_values("reading_id").rename(
    columns={
        "reading_id": "Reading ID",
        "date": "Date",
        "time": "Time",
        "systolic": "Systolic (mmHg)",
        "diastolic": "Diastolic (mmHg)",
        "pulse": "Pulse (bpm)",
    }
)

st.dataframe(
    display_data,
    hide_index=True
)

st.download_button(
    label="Download Displayed Records",
    data=df.to_csv(index=False).encode("utf-8"),
    file_name="bp-journal-filtered.csv",
    mime="text/csv",
)

# PDF report generation
st.divider()
st.header("Consultation Report")

st.write(
    "Download a consolidated PDF report containing "
    "the currently displayed measurements, statistical "
    "summaries and historical trends."
)

st.caption(
    "The report respects the selected filters and "
    "does not estimate missing measurement dates or times."
)

try:
    pdf_data = generate_pdf(
        df,
        scope=filter_mode,
        invalid_count=len(invalid_data),
        range_warning_count=len(
            find_device_range_warnings(df)
        ),
    )

    st.download_button(
        label="Download PDF Report",
        data=pdf_data,
        file_name="BP-Journal-Consultation-Report.pdf",
        mime="application/pdf",
        type="primary",
    )

except Exception as error:
    st.error(f"Unable to generate PDF report: {error}")

# Disclaimer
st.divider()

st.info(
    "BP Journal is intended for record keeping, descriptive "
    "analytics and medical consultation support. It does not "
    "provide medical diagnoses or treatment recommendations."
)