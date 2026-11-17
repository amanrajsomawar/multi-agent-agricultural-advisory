
from src.workflow import build_workflow


def run_test(name, inputs, expected_error=False):
    workflow = build_workflow()

    try:
        result = workflow.invoke({
            **inputs,
            "agent_logs": [],
            "errors": []
        })

        if expected_error:
            passed = len(result.get("errors", [])) > 0
        else:
            passed = (
                "final_advisory" in result
                and len(result.get("agent_logs", [])) == 4
                and result.get("requires_approval") is True
                and result.get("approved") is None
                and len(result.get("errors", [])) == 0
            )

        status = "PASSED" if passed else "FAILED"
        print(f"{name}: {status}")

        return passed

    except Exception as error:
        status = "PASSED" if expected_error else "FAILED"
        print(f"{name}: {status} - {error}")
        return expected_error


def main():

    scenarios = [
        {
            "nitrogen": 90, "phosphorus": 45, "potassium": 60,
            "soil_ph": 6.5, "temperature": 28,
            "humidity": 65, "rainfall": 120
        },
        {
            "nitrogen": 30, "phosphorus": 15, "potassium": 25,
            "soil_ph": 5.0, "temperature": 38,
            "humidity": 85, "rainfall": 15
        },
        {
            "nitrogen": 180, "phosphorus": 120, "potassium": 200,
            "soil_ph": 8.5, "temperature": 12,
            "humidity": 20, "rainfall": 250
        },
        {
            "nitrogen": 70, "phosphorus": 35, "potassium": 80,
            "soil_ph": 6.0, "temperature": 22,
            "humidity": 50, "rainfall": 80
        },
        {
            "nitrogen": 110, "phosphorus": 60, "potassium": 90,
            "soil_ph": 7.0, "temperature": 32,
            "humidity": 75, "rainfall": 160
        },
        {
            "nitrogen": 50, "phosphorus": 25, "potassium": 50,
            "soil_ph": 5.5, "temperature": 18,
            "humidity": 30, "rainfall": 30
        },
        {
            "nitrogen": 140, "phosphorus": 80, "potassium": 130,
            "soil_ph": 7.5, "temperature": 35,
            "humidity": 80, "rainfall": 200
        },
        {
            "nitrogen": 65, "phosphorus": 40, "potassium": 70,
            "soil_ph": 6.8, "temperature": 25,
            "humidity": 60, "rainfall": 100
        },
        {
            "nitrogen": 85, "phosphorus": 55, "potassium": 75,
            "soil_ph": 6.2, "temperature": 29,
            "humidity": 70, "rainfall": 140
        },
        {
            "nitrogen": 95, "phosphorus": 50, "potassium": 85,
            "soil_ph": 6.7, "temperature": 27,
            "humidity": 55, "rainfall": 110
        }
    ]

    passed = 0

    print("\nAGRICULTURAL MULTI-AGENT TEST RESULTS\n")

    for index, inputs in enumerate(scenarios, start=1):
        if run_test(f"Scenario {index}", inputs):
            passed += 1

    print("\n------------------------------")
    print(f"Tests passed: {passed}/10")
    print("------------------------------")


if __name__ == "__main__":
    main()
