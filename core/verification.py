from core.simulator import get_simulation_state


def verify_recovery():

    state = get_simulation_state()

    if not state["failed"]:

        return {
            "verified": True,
            "message": (
                "Verification successful. "
                "The simulated service has returned to a healthy state."
            )
        }

    return {
        "verified": False,
        "message": (
            "Verification failed. "
            "The simulated service is still unhealthy."
        )
    }