
def advisory_agent(state):
    """
    Advisory Agent with error handling and human approval.
    """

    # Stop report generation if an earlier agent failed
    existing_errors = state.get("errors", [])

    if existing_errors:
        error_message = (
            "Advisory generation stopped because one or more "
            "agents encountered errors."
        )

        return {
            "errors": existing_errors + [error_message],
            "agent_logs": state.get("agent_logs", []) + [
                "❌ Advisory Agent stopped due to previous errors."
            ],
            "requires_approval": False,
            "approved": None
        }

    try:
        soil = state.get("soil_analysis", {})
        weather = state.get("weather_analysis", {})
        crops = state.get("crop_recommendations", [])

        # Verify required agent results
        if not soil or not weather or not crops:
            raise ValueError(
                "Required soil, weather, or crop analysis is missing."
            )

        soil_recommendations = soil.get("recommendations", [])
        weather_recommendations = weather.get("recommendations", [])

        advisory = "AGRICULTURAL ADVISORY REPORT\n\n"

        advisory += "SOIL ANALYSIS:\n"
        for item in soil_recommendations:
            advisory += f"- {item}\n"

        advisory += "\nWEATHER ANALYSIS:\n"
        for item in weather_recommendations:
            advisory += f"- {item}\n"

        advisory += "\nCROP RECOMMENDATIONS:\n"
        for crop in crops:
            advisory += f"- {crop}\n"

        advisory += (
            "\nPlease consult a local agricultural expert before "
            "making major farming decisions."
        )

        log = (
            "Advisory Agent executed successfully. "
            "Report generated and awaiting human approval."
        )

        return {
            "final_advisory": advisory,
            "requires_approval": True,
            "approved": None,
            "agent_logs": state.get("agent_logs", []) + [log]
        }

    except Exception as error:

        error_message = f"Advisory Agent Error: {str(error)}"

        return {
            "errors": state.get("errors", []) + [error_message],
            "agent_logs": state.get("agent_logs", []) + [
                f"❌ {error_message}"
            ],
            "requires_approval": False,
            "approved": None
        }
