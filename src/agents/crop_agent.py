
from src.tools.crop_tool import recommend_crops


def crop_agent(state):
    """
    Crop Recommendation Agent with error handling.
    """

    try:
        crops = recommend_crops(
            nitrogen=state["nitrogen"],
            phosphorus=state["phosphorus"],
            potassium=state["potassium"],
            soil_ph=state["soil_ph"],
            temperature=state["temperature"],
            humidity=state["humidity"],
            rainfall=state["rainfall"]
        )

        log = f"Crop Agent executed successfully. Crops: {crops}"

        return {
            "crop_recommendations": crops,
            "agent_logs": state.get("agent_logs", []) + [log]
        }

    except Exception as error:

        error_message = f"Crop Agent Error: {str(error)}"

        return {
            "errors": state.get("errors", []) + [error_message],
            "agent_logs": state.get("agent_logs", []) + [
                f"❌ {error_message}"
            ]
        }
