from datetime import datetime

from database.db_manager import save_incident


def create_incident(
    metrics,
    investigation,
    recovery,
    verification
):

    incident = {

        "timestamp": datetime.now().strftime(
            "%Y-%m-%d %H:%M:%S"
        ),

        "severity": investigation["severity"],

        "root_cause": investigation["root_cause"],

        "cpu": metrics["cpu"],

        "memory": metrics["memory"],

        "disk": metrics["disk"],

        "recovery_status": (
            "SUCCESS"
            if recovery["success"]
            else "FAILED"
        ),

        "verification_status": (
            "VERIFIED"
            if verification["verified"]
            else "NOT VERIFIED"
        )
    }

    save_incident(incident)

    return {
        "verification": verification,
        "incident": incident
    }