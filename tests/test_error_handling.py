
from src.workflow import build_workflow


def test_invalid_soil_input():

    workflow = build_workflow()

    initial_state = {
        "nitrogen": -10,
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

    print("\nERROR HANDLING TEST RESULTS")

    print("\nErrors:", result.get("errors", []))

    print("\nAgent Logs:")
    for log in result.get("agent_logs", []):
        print(log)

    assert len(result.get("errors", [])) > 0

    assert "final_advisory" not in result

    assert result.get("requires_approval", False) is False

    assert result.get("approved") is None

    print("\nERROR PROPAGATION TEST PASSED")


if __name__ == "__main__":
    test_invalid_soil_input()
