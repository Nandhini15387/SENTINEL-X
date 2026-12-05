import psutil

from core.simulator import get_simulation_state


def collect_metrics():
    """
    Collect real laptop metrics and controlled simulation metrics.

    SAFETY:
    - Real CPU, memory and disk readings are read-only.
    - Simulated incidents only change the scenario values.
    - No system settings, files or services are modified.
    """

    # --------------------------------
    # 1. Collect REAL laptop metrics
    # --------------------------------

    real_cpu = psutil.cpu_percent(interval=0.2)

    real_memory = psutil.virtual_memory().percent

    real_disk = psutil.disk_usage("/").percent

    processes = len(psutil.pids())

    # --------------------------------
    # 2. Read simulation state
    # --------------------------------

    simulation = get_simulation_state()

    simulation_active = simulation["failed"]

    # --------------------------------
    # 3. Calculate scenario metrics
    # --------------------------------

    scenario_cpu = real_cpu
    scenario_memory = real_memory

    if simulation_active:
        scenario_cpu = max(real_cpu, 95)
        scenario_memory = max(real_memory, 90)

    # --------------------------------
    # 4. Return monitoring information
    # --------------------------------

    return {
        # Scenario values used by existing
        # anomaly detection and dashboard logic.
        "cpu": round(scenario_cpu, 2),
        "memory": round(scenario_memory, 2),
        "disk": round(real_disk, 2),

        # Actual readings from your laptop.
        "real_cpu": round(real_cpu, 2),
        "real_memory": round(real_memory, 2),
        "real_disk": round(real_disk, 2),

        # Other monitoring information.
        "processes": processes,

        "service_status": (
            "UNHEALTHY"
            if simulation_active
            else "HEALTHY"
        ),

        # Simulation transparency.
        "simulation_active": simulation_active,

        "data_source": (
            "SIMULATED INCIDENT"
            if simulation_active
            else "LIVE SYSTEM TELEMETRY"
        )
    }
