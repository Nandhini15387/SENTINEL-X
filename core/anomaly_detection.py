def detect_anomalies(metrics, history=None):

    anomalies = []

    # ==========================================
    # 1. CURRENT RESOURCE VALUES
    # ==========================================

    cpu = float(metrics.get("cpu", 0))
    memory = float(metrics.get("memory", 0))
    disk = float(metrics.get("disk", 0))

    # ==========================================
    # 2. CPU ANOMALY DETECTION
    # ==========================================

    if cpu >= 85:

        anomalies.append({
            "metric": "CPU Usage",
            "value": cpu,
            "severity": "CRITICAL",
            "message": "CPU utilization is critically high."
        })

    elif cpu >= 75:

        anomalies.append({
            "metric": "CPU Usage",
            "value": cpu,
            "severity": "WARNING",
            "message": "CPU utilization is above normal."
        })

    # ==========================================
    # 3. MEMORY ANOMALY DETECTION
    # ==========================================

    if memory >= 90:

        anomalies.append({
            "metric": "Memory Usage",
            "value": memory,
            "severity": "CRITICAL",
            "message": "Memory utilization is critically high."
        })

    elif memory >= 80:

        anomalies.append({
            "metric": "Memory Usage",
            "value": memory,
            "severity": "WARNING",
            "message": "Memory utilization is elevated."
        })

    # ==========================================
    # 4. DISK ANOMALY DETECTION
    # ==========================================

    if disk >= 90:

        anomalies.append({
            "metric": "Disk Usage",
            "value": disk,
            "severity": "CRITICAL",
            "message": "Disk space is critically low."
        })

    elif disk >= 80:

        anomalies.append({
            "metric": "Disk Usage",
            "value": disk,
            "severity": "WARNING",
            "message": "Disk utilization is elevated."
        })

    # ==========================================
    # 5. SIMULATED SERVICE FAILURE
    # ==========================================

    if metrics.get("service_status") == "UNHEALTHY":

        anomalies.append({
            "metric": "Simulated Service",
            "value": "UNHEALTHY",
            "severity": "CRITICAL",
            "message": "The simulated infrastructure service has failed."
        })

    # ==========================================
    # 6. PREDICTIVE TREND ANALYSIS
    # ==========================================

    if history and len(history) >= 4:

        resources = {
            "CPU Usage": "cpu",
            "Memory Usage": "memory",
            "Disk Usage": "disk"
        }

        for resource_name, key in resources.items():

            recent_values = [
                float(item.get(key, 0))
                for item in history[-5:]
                if item.get(key) is not None
            ]

            if len(recent_values) < 4:
                continue

            first_value = recent_values[0]
            last_value = recent_values[-1]

            increase = last_value - first_value

            # Require a meaningful sustained increase.
            increasing_steps = sum(
                1
                for previous, current in zip(
                    recent_values,
                    recent_values[1:]
                )
                if current > previous
            )

            if (
                increase >= 5
                and increasing_steps >= 3
                and last_value < 85
            ):

                anomalies.append({
                    "metric": f"{resource_name} Prediction",
                    "value": round(last_value, 2),
                    "severity": "WARNING",
                    "message": (
                        f"{resource_name} shows a sustained upward "
                        "trend. Early investigation is recommended."
                    )
                })

    return anomalies
