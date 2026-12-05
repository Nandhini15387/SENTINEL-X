# SENTINEL-X
### AI-Powered Predictive Infrastructure Monitoring and Controlled Self-Healing Platform

SENTINEL-X is an intelligent infrastructure operations platform designed to monitor system health, detect abnormal resource behaviour, investigate potential root causes, and perform controlled recovery with administrator authorization.

The platform combines live system telemetry, explainable anomaly detection, trend-based predictive warnings, diagnostic investigation, recovery verification, and incident history in a unified dashboard.

---

## 1. Problem Statement

Modern infrastructure environments require continuous monitoring to identify performance degradation and service failures before they become major incidents.

Traditional monitoring systems often focus on reporting problems after they occur, leaving administrators to investigate and resolve incidents manually.

SENTINEL-X addresses this challenge by combining continuous monitoring, early-warning intelligence, diagnostic reasoning, and approval-controlled recovery.

## 2. Proposed Solution

SENTINEL-X provides an integrated infrastructure monitoring and incident management workflow.

The platform:

1. Collects live system resource metrics.
2. Detects abnormal CPU, memory, and disk utilization.
3. Analyses historical readings to identify rising resource trends.
4. Investigates potential incident causes using explainable diagnostic rules.
5. Recommends recovery actions.
6. Requires administrator approval before recovery.
7. Verifies recovery and records incident results.

## 3. Key Features

### Real-Time Infrastructure Monitoring
- CPU utilization monitoring.
- Memory utilization monitoring.
- Disk utilization monitoring.
- Process count monitoring.
- Automatic telemetry refresh.

### Anomaly Detection
- Threshold-based anomaly identification.
- Warning and critical severity classification.
- Service health monitoring.

### Predictive Early-Warning Intelligence
- Analyses recent telemetry history.
- Identifies sustained upward resource trends.
- Generates early warnings when configured trend conditions are met.

### Root-Cause Investigation
- Evaluates multiple infrastructure indicators.
- Identifies likely incident causes.
- Displays supporting evidence.
- Provides recommended actions.

### Controlled Self-Healing
- Simulates infrastructure failures.
- Supports approval-controlled recovery.
- Prevents unauthorized recovery execution.

### Recovery Verification
- Checks whether the simulated incident has been resolved.
- Reports recovery outcomes.

### Incident Management
- Stores incident records in SQLite.
- Maintains recovery and verification status.
- Provides historical incident information.

## 4. System Architecture

The application follows a modular architecture.

```text
                 SENTINEL-X
                     |
             Streamlit Dashboard
                     |
          Live Infrastructure Monitoring
                     |
              Anomaly Detection
                     |
          Predictive Trend Analysis
                     |
            Root-Cause Investigation
                     |
          Administrator Authorization
                     |
             Recovery Controller
                     |
            Recovery Verification
                     |
             Incident Management
                     |
                SQLite Database
```

### Core Modules

| Module | Responsibility |
|---|---|
| monitoring.py | Collects live and simulated telemetry |
| anomaly_detection.py | Detects anomalies and resource trends |
| investigation.py | Performs diagnostic reasoning |
| simulator.py | Controls simulated infrastructure failures |
| recovery.py | Executes authorized simulated recovery |
| verification.py | Verifies recovery outcomes |
| incident_manager.py | Manages incident records |
| db_manager.py | Handles SQLite database operations |

## 5. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core application logic |
| Streamlit | Interactive dashboard |
| Pandas | Telemetry data processing |
| Psutil | Read-only system monitoring |
| SQLite | Incident history storage |
| CSS | Dashboard styling |

## 6. Installation

### Prerequisites
- Python installed.
- Git (optional).
- Windows, Linux, or macOS.

### Step 1: Clone the repository

```bash
git clone <repository-url>
cd SENTINEL-X
```

### Step 2: Create a virtual environment

```bash
python -m venv venv
```

### Step 3: Activate the virtual environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### Step 4: Install dependencies

```bash
python -m pip install -r requirements.txt
```

## 7. Running the Application

Start the Streamlit dashboard:

```bash
python -m streamlit run app.py
```

The application will provide a local dashboard address in the terminal.

Open that address in your browser.

## 8. AI and Intelligence Implementation

SENTINEL-X currently uses explainable, rule-based diagnostic reasoning and historical trend analysis.

### Anomaly Detection
Resource utilization is evaluated against configured thresholds to identify warning and critical conditions.

### Predictive Analysis
Recent telemetry readings are compared to identify sustained increases in CPU and memory utilization.

### Root-Cause Investigation
Multiple infrastructure indicators are evaluated to determine likely causes and generate evidence-backed recommendations.

**Implementation transparency:** The current implementation uses rule-based and trend-based intelligence. It does not claim to use a trained machine-learning model or an external large language model.

## 9. Testing and Evaluation

The prototype has been tested for:

- Live telemetry collection.
- Automatic monitoring refresh.
- Simulated infrastructure failure injection.
- CPU, memory, and service anomaly detection.
- Predictive trend analysis using controlled test readings.
- Root-cause investigation.
- Administrator-approved recovery.
- Recovery verification.
- SQLite incident history.

## 10. Safety and Authorization

SENTINEL-X is designed with laptop safety as a priority.

- Real system telemetry is collected in read-only mode.
- Infrastructure failures are introduced through controlled simulation.
- Recovery actions affect only the SENTINEL-X simulation.
- Administrator approval is required before recovery.
- Real operating-system services are not stopped or restarted.
- System settings and personal files are not modified.

## 11. Project Objective

The objective of SENTINEL-X is to demonstrate how intelligent monitoring, predictive analysis, explainable diagnostics, and controlled recovery can improve infrastructure reliability and reduce manual incident-response effort.

---

**SENTINEL-X — Monitor. Predict. Investigate. Recover. Verify.**