import streamlit as st
import plotly.express as px

from data_manager import (
    load_data,
    validate_data,
    calculate_statistics,
    find_device_range_warnings,
)


st.set_page_config(
    page_title="BP Journal",
    page_icon="❤️",
    layout="wide",
)

st.title("BP Journal")

st.caption(
    "Home Blood Pressure Tracking, Analytics and Reporting"
)

st.divider()

# Load and validate the dataset
try:
    raw_data = load_data()
    df, invalid_data = validate_data(raw_data)

except (OSError, ValueError) as error:
    st.error(f"Unable to load records: {error}")
    st.stop()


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
        "Some readings fall outside the documented "
        "device measurement ranges. Verify these entries."
    )

    with st.expander("View flagged readings"):
        st.dataframe(device_warnings)


# Overview
st.header("Overview")

statistics = calculate_statistics(df)

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Readings", len(df))

col2.metric(
    "Average Systolic",
    f"{statistics.loc['mean', 'systolic']:.1f} mmHg",
)

col3.metric(
    "Average Diastolic",
    f"{statistics.loc['mean', 'diastolic']:.1f} mmHg",
)

col4.metric(
    "Average Pulse",
    f"{statistics.loc['mean', 'pulse']:.1f} bpm",
)

st.divider()


# Statistical summary
st.header("Statistical Summary")

st.dataframe(statistics)


# Preserve the original measurement order
trend_data = df.sort_values(
    "reading_id", ascending=False
).copy()

trend_data["sequence"] = range(
    1, len(trend_data) + 1
)


# Blood pressure trends
st.header("Blood Pressure Trends")

bp_chart = px.line(
    trend_data,
    x="sequence",
    y=["systolic", "diastolic"],
    markers=True,
    labels={
        "sequence": "Measurement Sequence",
        "value": "Blood Pressure (mmHg)",
        "variable": "Measurement",
    },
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
        "sequence": "Measurement Sequence",
        "pulse": "Pulse Rate (bpm)",
    },
)

st.plotly_chart(pulse_chart)

st.caption(
    "Measurements are displayed from oldest to newest "
    "using their original sequence. The historical "
    "measurement dates and times have not been verified."
)

st.divider()


# Historical records
st.header("Measurement History")

st.dataframe(
    df.sort_values("reading_id"),
    hide_index=True,
)


# Disclaimer
st.divider()

st.info(
    "BP Journal is intended for record keeping, "
    "descriptive analytics and medical consultation support. "
    "It does not provide medical diagnoses or "
    "treatment recommendations."
)