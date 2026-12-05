from core.simulator import reset_simulation


def execute_recovery(approved=False):

    if not approved:

        return {
            "success": False,
            "message": "Recovery rejected. Administrator approval required."
        }

    # Safety boundary:
    # This function modifies only the SENTINEL-X simulation.
    # It does not restart or modify real operating-system services.

    reset_simulation()

    return {
        "success": True,
        "message": (
            "Simulated service recovery completed successfully."
        )
    }