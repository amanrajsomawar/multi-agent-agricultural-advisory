
from src.tools.weather_tool import analyze_weather


def weather_agent(state):
    """
    Weather Analysis Agent with error handling.
    """

    try:
        result = analyze_weather(
            temperature=state["temperature"],
            humidity=state["humidity"],
            rainfall=state["rainfall"]
        )

        log = "Weather Agent executed successfully."

        return {
            "weather_analysis": result,
            "agent_logs": state.get("agent_logs", []) + [log]
        }

    except Exception as error:

        error_message = f"Weather Agent Error: {str(error)}"

        return {
            "errors": state.get("errors", []) + [error_message],
            "agent_logs": state.get("agent_logs", []) + [
                f"❌ {error_message}"
            ]
        }
