from core.recovery import execute_recovery
from core.simulator import (
    inject_failure,
    get_simulation_state
)


def test_recovery_requires_approval():

    inject_failure()

    result = execute_recovery(approved=False)

    assert result["success"] is False
    assert get_simulation_state()["failed"] is True


def test_approved_recovery():

    inject_failure()

    result = execute_recovery(approved=True)

    assert result["success"] is True
    assert get_simulation_state()["failed"] is False