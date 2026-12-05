# SENTINEL-X — System Architecture

## 1. Architecture Overview

SENTINEL-X follows a modular architecture that separates infrastructure monitoring, anomaly detection, predictive analysis, diagnostic investigation, recovery, verification, and incident management.

The application uses Python for backend processing and Streamlit for the interactive dashboard.

## 2. High-Level Architecture

```text
                 ┌─────────────────────────┐
                 │    STREAMLIT DASHBOARD  │
                 │     User Interface      │
                 └────────────┬────────────┘
                              │
                              ▼
                 ┌─────────────────────────┐
                 │   MONITORING ENGINE     │
                 │  Live System Telemetry  │
                 └────────────┬────────────┘
                              │
                              ▼
                 ┌─────────────────────────┐
                 │   ANOMALY DETECTION     │
                 │ Threshold Evaluation   │
                 └────────────┬────────────┘
                              │
                              ▼
                 ┌─────────────────────────┐
                 │ PREDICTIVE INTELLIGENCE │
                 │   Trend Analysis        │
                 └────────────┬────────────┘
                              │
                              ▼
                 ┌─────────────────────────┐
                 │ ROOT-CAUSE INVESTIGATION│
                 │ Diagnostic Reasoning    │
                 └────────────┬────────────┘
                              │
                              ▼
                 ┌─────────────────────────┐
                 │ ADMINISTRATOR APPROVAL  │
                 └────────────┬────────────┘
                              │
                              ▼
                 ┌─────────────────────────┐
                 │    RECOVERY ENGINE      │
                 │ Controlled Simulation   │
                 └────────────┬────────────┘
                              │
                              ▼
                 ┌─────────────────────────┐
                 │  VERIFICATION ENGINE    │
                 │ Recovery Validation     │
                 └────────────┬────────────┘
                              │
                              ▼
                 ┌─────────────────────────┐
                 │   INCIDENT MANAGEMENT  │
                 │     SQLite Database    │
                 └─────────────────────────┘
```

## 3. Component Responsibilities

### 3.1 Dashboard — app.py

The main application entry point.

Responsibilities:
- Displays infrastructure metrics.
- Refreshes telemetry automatically.
- Displays anomaly alerts.
- Shows predictive warnings.
- Provides investigation and recovery controls.
- Displays incident history.

### 3.2 Monitoring — core/monitoring.py

Collects:
- CPU utilization.
- Memory utilization.
- Disk utilization.
- Running process count.

Uses the Psutil library for read-only system telemetry.

It also obtains controlled simulation state and distinguishes actual system readings from simulated incident values.

### 3.3 Anomaly Detection — core/anomaly_detection.py

Evaluates infrastructure metrics against configured thresholds.

Identifies:
- CPU utilization anomalies.
- Memory utilization anomalies.
- Disk utilization anomalies.
- Simulated service failures.

Assigns warning and critical severity levels.

### 3.4 Predictive Intelligence

Analyses recent telemetry history to identify sustained resource utilization increases.

The trend-based engine generates early warnings when configured conditions are satisfied.

### 3.5 Investigation — core/investigation.py

Performs explainable diagnostic reasoning.

Responsibilities:
- Evaluates abnormal metrics.
- Identifies likely root causes.
- Calculates diagnostic confidence scores.
- Displays supporting evidence.
- Recommends corrective actions.

### 3.6 Simulator — core/simulator.py

Provides a controlled environment for infrastructure failure testing.

Responsibilities:
- Injects simulated failures.
- Maintains simulation state.
- Resets simulated failures.

It does not modify actual operating-system services.

### 3.7 Recovery — core/recovery.py

Executes recovery only after explicit administrator authorization.

The current implementation resets the controlled simulation rather than modifying real infrastructure.

### 3.8 Verification — core/verification.py

Checks whether the simulated failure has been resolved.

Reports the recovery verification outcome.

### 3.9 Incident Management — core/incident_manager.py

Coordinates incident records and recovery results.

### 3.10 Database — database/db_manager.py

Uses SQLite to store incident information, including:
- Incident details.
- Resource metrics.
- Severity.
- Recovery status.
- Verification results.

## 4. Incident Response Workflow

The SENTINEL-X workflow follows these stages:

1. Monitor infrastructure resources.
2. Collect telemetry readings.
3. Detect abnormal conditions.
4. Analyse historical trends.
5. Investigate the likely root cause.
6. Present recommendations.
7. Obtain administrator approval.
8. Execute controlled recovery.
9. Verify recovery success.
10. Store the incident record.

## 5. Data Flow

The monitoring engine supplies metrics to the anomaly detection and investigation modules.

Historical readings are used by predictive trend analysis.

Diagnostic results are displayed through the dashboard.

After administrator authorization, the recovery module interacts with the simulation controller.

The verification module checks the resulting state.

Finally, incident management stores the outcome in SQLite.

## 6. Security and Safety Architecture

SENTINEL-X follows a safety-first design.

- Actual system monitoring is read-only.
- Failure injection is restricted to controlled simulation.
- Recovery requires explicit administrator approval.
- Recovery does not stop or restart real services.
- Personal files and operating-system settings are not modified.
- Recovery outcomes are independently checked.

## 7. Future Enhancements

Potential future improvements include:

- Machine-learning-based anomaly detection.
- More advanced time-series forecasting.
- Integration with cloud infrastructure monitoring.
- Role-based access control.
- Distributed monitoring agents.
- Production-grade recovery integrations with strict authorization.

---

**SENTINEL-X — A modular approach to predictive infrastructure operations.**