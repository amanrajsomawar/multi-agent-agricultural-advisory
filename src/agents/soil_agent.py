
from src.tools.soil_tool import analyze_soil


def soil_agent(state):
    """
    Soil Analysis Agent with error handling.
    """

    try:
        result = analyze_soil(
            nitrogen=state["nitrogen"],
            phosphorus=state["phosphorus"],
            potassium=state["potassium"],
            soil_ph=state["soil_ph"]
        )

        log = "Soil Agent executed successfully."

        return {
            "soil_analysis": result,
            "agent_logs": state.get("agent_logs", []) + [log]
        }

    except Exception as error:

        error_message = f"Soil Agent Error: {str(error)}"

        return {
            "errors": state.get("errors", []) + [error_message],
            "agent_logs": state.get("agent_logs", []) + [
                f"❌ {error_message}"
            ]
        }
