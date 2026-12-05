import streamlit as st


def display_alerts(anomalies):

    if not anomalies:

        st.success("All monitored resources are healthy.")

        return

    for anomaly in anomalies:

        if anomaly["severity"] == "CRITICAL":

            st.error(
                f"🚨 {anomaly['metric']}: "
                f"{anomaly['message']}"
            )

        else:

            st.warning(
                f"⚠️ {anomaly['metric']}: "
                f"{anomaly['message']}"
            )