SIMULATION_STATE = {
    "failed": False
}


def inject_failure():

    SIMULATION_STATE["failed"] = True


def reset_simulation():

    SIMULATION_STATE["failed"] = False


def get_simulation_state():

    return SIMULATION_STATE.copy()