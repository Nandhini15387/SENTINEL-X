# SENTINEL-X — AI Implementation and Evaluation

## 1. Introduction

SENTINEL-X is an intelligent infrastructure monitoring and controlled recovery prototype.

It combines rule-based anomaly detection, historical trend analysis, and explainable diagnostic reasoning to identify infrastructure risks and support incident response.

The objective is to detect abnormal behaviour, identify likely causes, recommend corrective actions, and verify recovery outcomes.

## 2. Intelligence Architecture

The current implementation consists of three primary intelligence components:

1. Rule-Based Anomaly Detection
2. Trend-Based Predictive Analysis
3. Explainable Root-Cause Investigation

These components work together to provide infrastructure health insights.

## 3. Rule-Based Anomaly Detection

**Module:** `core/anomaly_detection.py`

The anomaly detection engine evaluates resource utilization against predefined thresholds.

### Configured Detection Thresholds

| Resource | Warning | Critical |
|---|---:|---:|
| CPU | 75% | 85% |
| Memory | 80% | 90% |
| Disk | 80% | 90% |

The engine also identifies simulated service failures.

### Detection Process

1. Receive current infrastructure metrics.
2. Compare resource utilization with configured thresholds.
3. Identify abnormal conditions.
4. Assign severity levels.
5. Return detected anomalies to the dashboard.

## 4. Predictive Early-Warning Analysis

**Module:** `core/anomaly_detection.py`

The predictive component analyses historical telemetry readings to identify sustained increases in resource utilization.

### Methodology

- Collect recent CPU and memory readings.
- Compare earlier and later readings.
- Evaluate changes against configured trend conditions.
- Generate predictive warnings when the required increase is detected.

### Evaluation

Controlled test readings were used to validate CPU and memory trend detection.

The tests confirmed that qualifying upward trends generated predictive warnings.

During live dashboard testing, 15 telemetry readings were analysed without generating a predictive warning. This was expected because the actual readings did not meet the configured trend conditions.

**Important:** Predictive warnings are conditional. The system does not generate artificial warnings when the evidence does not support them.

## 5. Explainable Root-Cause Investigation

**Module:** `core/investigation.py`

The investigation engine uses multi-factor diagnostic reasoning to identify likely infrastructure problems.

### Investigation Inputs

- CPU utilization.
- Memory utilization.
- Disk utilization.
- Service health.
- Detected anomalies.

### Investigation Outputs

- Likely root cause.
- Incident severity.
- Supporting evidence.
- Diagnostic confidence score.
- Contributing factors.
- Recommended action.

### Explainability

The system provides supporting evidence for its conclusions rather than presenting an unexplained result.

For simulated service failures, the recommendation requires administrator approval before recovery.

## 6. Controlled Recovery Intelligence

**Modules:**
- `core/recovery.py`
- `core/simulator.py`
- `core/verification.py`

The recovery workflow is authorization-controlled.

### Recovery Workflow

1. Detect a simulated failure.
2. Investigate the incident.
3. Display the recommended action.
4. Request administrator approval.
5. Execute the controlled recovery.
6. Verify the resulting simulation state.
7. Record the incident outcome.

The current prototype does not perform real operating-system service recovery.

## 7. Testing and Evaluation Results

The prototype was tested through controlled scenarios and dashboard operation.

| Test Case | Expected Result | Outcome |
|---|---|---|
| Live CPU monitoring | Display actual CPU usage | PASSED |
| Memory monitoring | Display actual memory usage | PASSED |
| Disk monitoring | Display actual disk usage | PASSED |
| Automatic telemetry refresh | Update readings automatically | PASSED |
| Simulated failure injection | Generate a controlled failure | PASSED |
| Anomaly detection | Identify critical anomalies | PASSED |
| CPU trend detection | Detect qualifying upward trend | PASSED |
| Memory trend detection | Detect qualifying upward trend | PASSED |
| Root-cause investigation | Display likely cause and evidence | PASSED |
| Administrator authorization | Require approval before recovery | PASSED |
| Controlled recovery | Reset simulated failure | PASSED |
| Recovery verification | Confirm successful recovery | PASSED |
| Incident history | Store incident records | PASSED |

### Live Predictive Monitoring Observation

During one live dashboard test:

- Telemetry readings analysed: 15
- Predictive warnings: 0

This result was consistent with the absence of a qualifying upward resource trend.

The trend-detection logic was separately validated using controlled test readings.

## 8. Limitations

The current prototype has the following limitations:

1. Anomaly detection uses predefined thresholds.
2. Predictive analysis uses historical trend conditions rather than a trained forecasting model.
3. Root-cause investigation uses rule-based diagnostic reasoning.
4. Diagnostic confidence scores are heuristic indicators, not statistically calibrated probabilities.
5. Recovery is limited to the controlled simulation environment.
6. The prototype has not yet been validated against large-scale production infrastructure.

## 9. Future AI Enhancements

Potential improvements include:

- Machine-learning-based anomaly detection.
- Time-series forecasting models.
- Adaptive thresholds based on historical behaviour.
- Advanced root-cause correlation.
- Natural-language incident explanations.
- Integration with cloud monitoring platforms.
- Production-grade recovery with role-based authorization and audit controls.

## 10. Conclusion

SENTINEL-X demonstrates how infrastructure monitoring, predictive trend analysis, explainable diagnostics, and controlled recovery can be integrated into a unified operations platform.

Its safety-first design separates real system observation from simulated failure and recovery operations.

The prototype provides a foundation for developing more advanced AI-assisted infrastructure operations systems.

---

**SENTINEL-X — Monitor. Predict. Investigate. Recover. Verify.**