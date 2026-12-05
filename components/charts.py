import streamlit as st
import pandas as pd


def display_charts(history):

    st.subheader("📈 Resource Usage History")

    if not history:
        st.info("Waiting for monitoring data.")
        return

    dataframe = pd.DataFrame(history)

    required_columns = ["cpu", "memory", "disk"]

    if not all(column in dataframe.columns for column in required_columns):
        st.warning("Resource history data is incomplete.")
        return

    # Convert readings into numeric values
    for column in required_columns:
        dataframe[column] = pd.to_numeric(
            dataframe[column],
            errors="coerce"
        )

    # Remove invalid readings
    chart_data = dataframe[required_columns].dropna().copy()

    if chart_data.empty:
        st.info("Waiting for valid telemetry readings.")
        return

    # Keep resource percentages within 0–100
    chart_data = chart_data.clip(lower=0, upper=100)

    # Rename chart labels
    chart_data.columns = ["CPU", "Memory", "Disk"]

    # Reset index for clean chronological plotting
    chart_data = chart_data.reset_index(drop=True)

    # Display chart
    st.line_chart(
        chart_data,
        height=320
    )

    st.caption(
        "LIVE RESOURCE HISTORY • CPU, MEMORY AND DISK USAGE (%)"
    )
