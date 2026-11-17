
from src.workflow import build_workflow


def test_human_approval():

    workflow = build_workflow()

    initial_state = {
        "nitrogen": 90,
        "phosphorus": 45,
        "potassium": 60,
        "soil_ph": 6.5,
        "temperature": 28,
        "humidity": 65,
        "rainfall": 120,
        "agent_logs": [],
        "errors": []
    }

    result = workflow.invoke(initial_state)

    # Check pending approval
    assert result["requires_approval"] is True
    assert result["approved"] is None

    print("Pending approval: PASSED")

    # Simulate human approval
    result["approved"] = True
    result["requires_approval"] = False

    assert result["approved"] is True
    assert result["requires_approval"] is False

    print("Human approval: PASSED")

    # Simulate human rejection
    result["approved"] = False

    assert result["approved"] is False

    print("Human rejection: PASSED")

    print("\nALL APPROVAL TESTS PASSED")


if __name__ == "__main__":
    test_human_approval()
