import streamlit as st
import pandas as pd
from datetime import datetime
from pathlib import Path

from streamlit_autorefresh import st_autorefresh

from core.monitoring import collect_metrics
from core.anomaly_detection import detect_anomalies
from core.investigation import investigate_incident
from core.recovery import execute_recovery
from core.verification import verify_recovery
from core.simulator import (
    inject_failure,
    reset_simulation,
    get_simulation_state
)
from core.incident_manager import create_incident
from database.db_manager import initialize_database, get_incidents

from components.metrics import display_metrics
from components.charts import display_charts
from components.alerts import display_alerts


# =====================================================
# PAGE CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="SENTINEL-X | Obsidian Authority",
    page_icon="⬛",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Load custom CSS
css_path = Path(__file__).parent / "assets" / "style.css"

if css_path.exists():
    with open(css_path, encoding="utf-8") as css_file:
        st.markdown(
            f"<style>{css_file.read()}</style>",
            unsafe_allow_html=True
        )

initialize_database()


# =====================================================
# SESSION STATE
# =====================================================

defaults = {
    "history": [],
    "investigation": None,
    "last_incident": None,
    "recovery_message": None,
    "recovery_approved": False
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value


# =====================================================
# AUTOMATIC MONITORING REFRESH
# =====================================================

# Automatically rerun the dashboard every 5 seconds.
# Each rerun collects a new telemetry reading.
# This does not generate artificial system load.

st_autorefresh(
    interval=5000,
    limit=None,
    key="sentinel_x_auto_refresh"
)


# =====================================================
# HEADER
# =====================================================

st.markdown(
    """
    <div class="top-line">
        <span class="top-line-left">
            SENTINEL-X <span class="separator">/</span> OPERATIONS INTELLIGENCE
        </span>
        <span class="top-line-right">
            AUTONOMOUS INFRASTRUCTURE SYSTEM
        </span>
    </div>
    """,
    unsafe_allow_html=True
)

st.html("""
<div class="hero-section">
    <div class="hero-left">
        <div class="eyebrow">
            <span class="eyebrow-dot"></span>
            INTELLIGENCE • MONITORING • RESPONSE
        </div>
        <h1 class="hero-title">
            SENTINEL<span class="hero-x">X</span>
        </h1>
        <div class="hero-subtitle">
            OBSIDIAN AUTHORITY
        </div>
        <p class="hero-description">
            An intelligent infrastructure operations system
            engineered to detect anomalies, investigate failures
            and orchestrate controlled recovery.
        </p>
    </div>
    <div class="hero-right">
        <div class="hero-symbol">X</div>
        <div class="hero-symbol-caption">
            SYSTEM INTELLIGENCE
        </div>
        <div class="hero-symbol-line"></div>
        <div class="hero-symbol-number">
            01 / SENTINEL CORE
        </div>
    </div>
</div>
""")


# =====================================================
# SIDEBAR
# =====================================================

with st.sidebar:

    st.markdown(
        """
        <div class="sidebar-brand">
            <div class="sidebar-brand-icon">X</div>
            <div>
                <div class="sidebar-brand-title">SENTINEL-X</div>
                <div class="sidebar-brand-caption">COMMAND INTERFACE</div>
            </div>
        </div>

        <div class="sidebar-divider"></div>

        <div class="sidebar-section-label">SYSTEM CONTROL</div>
        """,
        unsafe_allow_html=True
    )

    st.success("MONITORING ACTIVE")

    st.markdown(
        '<div class="sidebar-section-label">SIMULATION ENVIRONMENT</div>',
        unsafe_allow_html=True
    )

    st.caption(
        "Controlled testing environment. "
        "Real machine services are not modified."
    )

    if st.button(
        "INJECT TEST FAILURE",
        use_container_width=True
    ):
        inject_failure()
        st.session_state.investigation = None
        st.session_state.recovery_message = None
        st.session_state.last_incident = None
        st.session_state.recovery_approved = False
        st.rerun()

    if st.button(
        "RESET SIMULATION",
        use_container_width=True
    ):
        reset_simulation()
        st.session_state.investigation = None
        st.session_state.recovery_message = None
        st.session_state.last_incident = None
        st.session_state.recovery_approved = False
        st.rerun()

    simulation = get_simulation_state()

    st.markdown(
        '<div class="sidebar-section-label">SERVICE STATUS</div>',
        unsafe_allow_html=True
    )

    if simulation["failed"]:
        st.error("SERVICE UNHEALTHY")
    else:
        st.success("SERVICE OPERATIONAL")

    st.markdown(
        """
        <div class="sidebar-bottom">
            <div class="sidebar-divider"></div>
            <div class="sidebar-footer-title">SECURITY PROTOCOL</div>
            <div class="sidebar-footer-text">
                Read-only system monitoring.<br>
                Recovery requires authorization.<br>
                Simulation-only modifications.
            </div>
            <div class="sidebar-version">SENTINEL-X • PROTOTYPE 01</div>
        </div>
        """,
        unsafe_allow_html=True
    )


# =====================================================
# SYSTEM STATUS STRIP
# =====================================================

simulation = get_simulation_state()

if simulation["failed"]:
    system_status = "DEGRADED"
    status_class = "status-critical"
else:
    system_status = "OPERATIONAL"
    status_class = "status-healthy"

st.html(f"""
<div class="status-strip">
    <div class="status-strip-item">
        <span class="status-label">SYSTEM STATUS</span>
        <span class="{status_class}">
            <span class="status-dot"></span>
            {system_status}
        </span>
    </div>
    <div class="status-strip-item">
        <span class="status-label">ENVIRONMENT</span>
        <span class="status-value">LOCAL MONITORING</span>
    </div>
    <div class="status-strip-item">
        <span class="status-label">CONTROL MODE</span>
        <span class="status-value">APPROVAL REQUIRED</span>
    </div>
    <div class="status-strip-item">
        <span class="status-label">DATA MODE</span>
        <span class="status-value">
            {"SIMULATION ACTIVE" if simulation["failed"] else "LIVE TELEMETRY"}
        </span>
    </div>
</div>
""")


# =====================================================
# INFRASTRUCTURE MONITORING
# =====================================================

st.markdown(
    """
    <div class="section-heading">
        <div class="section-index">01</div>
        <div>
            <div class="section-title">Infrastructure Overview</div>
            <div class="section-description">
                LIVE SYSTEM TELEMETRY AND RESOURCE INTELLIGENCE
            </div>
        </div>
    </div>
    """,
    unsafe_allow_html=True
)

# Collect a fresh reading on every automatic rerun.
metrics = collect_metrics()

metrics["timestamp"] = datetime.now().strftime("%H:%M:%S")

st.session_state.history.append(metrics)

# Retain only the latest 30 readings.
st.session_state.history = st.session_state.history[-30:]


# =====================================================
# REAL LAPTOP TELEMETRY
# =====================================================

st.markdown(
    "### LIVE TELEMETRY — ACTUAL MACHINE READINGS"
)

st.caption(
    "These readings are collected directly from your laptop "
    "using read-only system monitoring."
)

real_col1, real_col2, real_col3 = st.columns(3)

with real_col1:
    st.metric(
        label="ACTUAL CPU USAGE",
        value=f"{metrics['real_cpu']:.2f}%"
    )

with real_col2:
    st.metric(
        label="ACTUAL MEMORY USAGE",
        value=f"{metrics['real_memory']:.2f}%"
    )

with real_col3:
    st.metric(
        label="ACTUAL DISK USAGE",
        value=f"{metrics['real_disk']:.2f}%"
    )


# =====================================================
# DATA SOURCE TRANSPARENCY
# =====================================================

if metrics["simulation_active"]:

    st.warning(
        "SIMULATED INCIDENT ACTIVE — "
        "Scenario CPU and memory values are artificially elevated "
        "for demonstration. The actual laptop readings above remain real."
    )

else:

    st.success(
        "LIVE MONITORING MODE — "
        "No simulated failure is currently active."
    )


# =====================================================
# SCENARIO METRICS
# =====================================================

st.markdown("### INCIDENT ANALYSIS METRICS")

st.caption(
    "These values are used by the anomaly detection engine. "
    "During a simulated incident, CPU and memory scenario values "
    "may differ from actual machine readings."
)

display_metrics(metrics)

st.markdown(
    f"""
    <div class="last-updated">
        LAST TELEMETRY UPDATE
        <span>{datetime.now().strftime('%d %B %Y • %H:%M:%S')}</span>
    </div>
    """,
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subsection-heading">RESOURCE INTELLIGENCE — SCENARIO DATA</div>',
    unsafe_allow_html=True
)

display_charts(st.session_state.history)


# =====================================================
# ANOMALY DETECTION
# =====================================================

st.markdown(
    '<div class="major-divider"></div>',
    unsafe_allow_html=True
)

st.markdown(
    """
    <div class="section-heading">
        <div class="section-index">02</div>
        <div>
            <div class="section-title">Threat & Anomaly Intelligence</div>
            <div class="section-description">
                CONTINUOUS RESOURCE ANALYSIS AND EXCEPTION DETECTION
            </div>
        </div>
    </div>
    """,
    unsafe_allow_html=True
)

anomalies = detect_anomalies(
    metrics,
    st.session_state.history
)

# Separate actual anomalies from predictive warnings.
predictive_warnings = [
    item for item in anomalies
    if "Prediction" in item.get("metric", "")
]

current_anomalies = [
    item for item in anomalies
    if "Prediction" not in item.get("metric", "")
]


# =====================================================
# CURRENT ANOMALY DISPLAY
# =====================================================

st.markdown("### CURRENT ANOMALY DETECTION")

if current_anomalies:

    st.markdown(
        f"""
        <div class="alert-summary alert-summary-critical">
            <div class="alert-summary-number">
                {len(current_anomalies):02d}
            </div>
            <div>
                <div class="alert-summary-title">
                    CURRENT ANOMALIES DETECTED
                </div>
                <div class="alert-summary-description">
                    Infrastructure exceptions require investigation.
                </div>
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

    display_alerts(current_anomalies)

else:

    st.markdown(
        """
        <div class="alert-summary alert-summary-healthy">
            <div class="alert-summary-number">00</div>
            <div>
                <div class="alert-summary-title">
                    NO CURRENT ANOMALIES
                </div>
                <div class="alert-summary-description">
                    No configured resource thresholds are currently breached.
                </div>
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )


# =====================================================
# PREDICTIVE FAILURE INTELLIGENCE
# =====================================================

st.markdown(
    '<div class="major-divider"></div>',
    unsafe_allow_html=True
)

st.markdown(
    """
    <div class="section-heading">
        <div class="section-index">03</div>
        <div>
            <div class="section-title">
                Early Warning Intelligence
            </div>
            <div class="section-description">
                RESOURCE TREND ANALYSIS AND PREDICTIVE RISK DETECTION
            </div>
        </div>
    </div>
    """,
    unsafe_allow_html=True
)

st.markdown(
    """
    <div class="investigation-intro">
        SENTINEL-X examines recent resource readings to identify
        sustained upward trends and highlight potential infrastructure
        risks before configured critical thresholds are reached.
    </div>
    """,
    unsafe_allow_html=True
)

prediction_col1, prediction_col2 = st.columns(2)

with prediction_col1:

    st.metric(
        label="PREDICTIVE WARNINGS",
        value=f"{len(predictive_warnings):02d}"
    )

with prediction_col2:

    st.metric(
        label="READINGS ANALYSED",
        value=len(st.session_state.history)
    )

if predictive_warnings:

    st.warning(
        "EARLY WARNING — Potential resource risks identified. "
        "These are trend-based estimates, not confirmed failures."
    )

    for warning in predictive_warnings:

        with st.container(border=True):

            warning_col1, warning_col2 = st.columns([2, 1])

            with warning_col1:

                st.markdown(
                    f"#### {warning['metric']}"
                )

                st.write(warning["message"])

            with warning_col2:

                st.metric(
                    label="LATEST READING",
                    value=f"{warning['value']:.2f}%"
                )

            st.caption(
                "STATUS: PREDICTIVE WARNING — INVESTIGATION RECOMMENDED"
            )

else:

    if len(st.session_state.history) < 4:

        st.info(
            "PREDICTIVE ENGINE INITIALIZING — "
            "At least four telemetry readings are required "
            "before trend analysis can generate early warnings."
        )

    else:

        st.success(
            "NO PREDICTIVE RESOURCE RISKS DETECTED — "
            "No qualifying sustained upward trend was identified "
            "in the available readings."
        )

st.caption(
    "Method: Explainable trend-based analysis. "
    "Predictions require sufficient historical readings and "
    "do not guarantee that a failure will occur."
)


# =====================================================
# ROOT CAUSE INVESTIGATION
# =====================================================

st.markdown(
    '<div class="major-divider"></div>',
    unsafe_allow_html=True
)

st.markdown(
    """
    <div class="section-heading">
        <div class="section-index">04</div>
        <div>
            <div class="section-title">Root Cause Intelligence</div>
            <div class="section-description">
                INCIDENT INVESTIGATION AND DIAGNOSTIC ANALYSIS
            </div>
        </div>
    </div>
    """,
    unsafe_allow_html=True
)

st.markdown(
    """
    <div class="investigation-intro">
        Investigate infrastructure anomalies and identify their
        likely causes using the current diagnostic engine.
    </div>
    """,
    unsafe_allow_html=True
)

if st.button(
    "INITIATE INVESTIGATION",
    type="primary",
    use_container_width=True,
    key="initiate_investigation"
):

    try:

        st.session_state.investigation = investigate_incident(
            metrics,
            current_anomalies
        )

        st.session_state.recovery_message = None
        st.session_state.last_incident = None
        st.session_state.recovery_approved = False

        st.success("Investigation completed successfully.")

        st.rerun()

    except Exception as error:

        st.error("Investigation failed.")
        st.exception(error)


if st.session_state.investigation:

    investigation = st.session_state.investigation

    st.markdown(
        """
        <div class="result-label">
            DIAGNOSTIC REPORT / INVESTIGATION COMPLETE
        </div>
        """,
        unsafe_allow_html=True
    )

    left, right = st.columns([1.5, 1])

    with left:

        st.markdown("#### LIKELY ROOT CAUSE")

        st.info(investigation["root_cause"])

        st.markdown("#### SUPPORTING EVIDENCE")

        for index, evidence in enumerate(
            investigation["evidence"],
            start=1
        ):

            st.markdown(
                f"""
                <div class="evidence-item">
                    <span class="evidence-number">{index:02d}</span>
                    <span>{evidence}</span>
                </div>
                """,
                unsafe_allow_html=True
            )

    with right:

        st.markdown("#### INCIDENT SEVERITY")

        severity = str(investigation["severity"]).upper()

        if severity == "HEALTHY":
            st.success(severity)

        elif severity in ["CRITICAL", "HIGH"]:
            st.error(severity)

        else:
            st.warning(severity)

        st.markdown("#### RECOMMENDED ACTION")

        st.success(investigation["recommendation"])


    # =================================================
    # APPROVAL AND CONTROLLED RECOVERY
    # =================================================

    st.markdown(
        '<div class="major-divider"></div>',
        unsafe_allow_html=True
    )

    st.markdown(
        """
        <div class="section-heading">
            <div class="section-index">05</div>
            <div>
                <div class="section-title">Controlled Recovery</div>
                <div class="section-description">
                    AUTHORIZATION-GATED SIMULATED SELF-HEALING
                </div>
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

    if severity != "HEALTHY":

        st.markdown(
            """
            <div class="approval-panel">
                <div class="approval-panel-title">
                    AUTHORIZATION REQUIRED
                </div>
                <div class="approval-panel-description">
                    The recovery operation is restricted to the
                    SENTINEL-X simulation environment. It will not
                    restart, terminate or modify real system services.
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

        approved = st.checkbox(
            "I authorize the simulated recovery operation.",
            key="recovery_approved"
        )

        if st.button(
            "EXECUTE AUTHORIZED RECOVERY",
            type="primary",
            use_container_width=True
        ):

            if approved:

                recovery_result = execute_recovery(
                    approved=True
                )

                st.session_state.recovery_message = recovery_result

                if recovery_result["success"]:

                    verification = verify_recovery()

                    incident = create_incident(
                        metrics,
                        investigation,
                        recovery_result,
                        verification
                    )

                    st.session_state.last_incident = incident

                st.rerun()

            else:

                st.error(
                    "Authorization denied. "
                    "Please approve the simulated recovery first."
                )

    else:

        st.success(
            "System is healthy. No recovery operation is required."
        )


# =====================================================
# RECOVERY VERIFICATION
# =====================================================

if st.session_state.recovery_message:

    st.markdown(
        '<div class="major-divider"></div>',
        unsafe_allow_html=True
    )

    st.markdown(
        """
        <div class="section-heading">
            <div class="section-index">06</div>
            <div>
                <div class="section-title">Recovery Verification</div>
                <div class="section-description">
                    POST-RECOVERY VALIDATION AND SERVICE CONFIRMATION
                </div>
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

    result = st.session_state.recovery_message

    if result["success"]:
        st.success(result["message"])
    else:
        st.error(result["message"])

    if st.session_state.last_incident:

        verification = st.session_state.last_incident["verification"]

        if verification["verified"]:
            st.success("RECOVERY VERIFICATION: SUCCESS")
        else:
            st.error("RECOVERY VERIFICATION: FAILED")

        st.write(verification["message"])


# =====================================================
# INCIDENT ARCHIVE
# =====================================================

st.markdown(
    '<div class="major-divider"></div>',
    unsafe_allow_html=True
)

st.markdown(
    """
    <div class="section-heading">
        <div class="section-index">07</div>
        <div>
            <div class="section-title">Incident Intelligence Archive</div>
            <div class="section-description">
                HISTORICAL INCIDENT RECORDS AND RECOVERY OPERATIONS
            </div>
        </div>
    </div>
    """,
    unsafe_allow_html=True
)

incidents = get_incidents()

if incidents:

    incident_df = pd.DataFrame(incidents)

    st.dataframe(
        incident_df,
        use_container_width=True,
        hide_index=True
    )

    st.caption(
        f"{len(incidents)} recorded incident(s) available."
    )

else:

    st.markdown(
        """
        <div class="empty-state">
            <div class="empty-state-symbol">X</div>
            <div class="empty-state-title">NO INCIDENT RECORDS</div>
            <div class="empty-state-description">
                Incident intelligence will appear here
                when an incident is recorded.
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )


# =====================================================
# FOOTER
# =====================================================

st.html("""
<div class="footer-container">
    <div class="footer-brand">
        SENTINEL<span>X</span>
    </div>
    <div class="footer-tagline">
        DON'T JUST DETECT FAILURES.
        PREDICT. DIAGNOSE. HEAL. LEARN.
    </div>
    <div class="footer-bottom">
        <span>
            AUTONOMOUS INFRASTRUCTURE OPERATIONS SYSTEM
        </span>
        <span>OBSIDIAN AUTHORITY • 2026</span>
    </div>
</div>
""")
