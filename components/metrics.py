import streamlit as st


def display_metrics(metrics):

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "CPU Usage",
        f"{metrics['cpu']}%"
    )

    col2.metric(
        "Memory Usage",
        f"{metrics['memory']}%"
    )

    col3.metric(
        "Disk Usage",
        f"{metrics['disk']}%"
    )

    col4.metric(
        "Running Processes",
        metrics["processes"]
    )

    if metrics["service_status"] == "HEALTHY":

        st.success("Infrastructure Status: HEALTHY")

    else:

        st.error("Infrastructure Status: UNHEALTHY")