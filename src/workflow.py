
from langgraph.graph import StateGraph, START, END

from src.state import AgriculturalState
from src.agents.soil_agent import soil_agent
from src.agents.weather_agent import weather_agent
from src.agents.crop_agent import crop_agent
from src.agents.advisory_agent import advisory_agent


def route_after_soil(state: AgriculturalState):
    if state.get("errors"):
        return "stop"
    return "continue"


def route_after_weather(state: AgriculturalState):
    if state.get("errors"):
        return "stop"
    return "continue"


def route_after_crop(state: AgriculturalState):
    if state.get("errors"):
        return "stop"
    return "continue"


def build_workflow():
    graph = StateGraph(AgriculturalState)

    graph.add_node("soil_agent", soil_agent)
    graph.add_node("weather_agent", weather_agent)
    graph.add_node("crop_agent", crop_agent)
    graph.add_node("advisory_agent", advisory_agent)

    graph.add_edge(START, "soil_agent")

    graph.add_conditional_edges(
        "soil_agent",
        route_after_soil,
        {
            "continue": "weather_agent",
            "stop": END
        }
    )

    graph.add_conditional_edges(
        "weather_agent",
        route_after_weather,
        {
            "continue": "crop_agent",
            "stop": END
        }
    )

    graph.add_conditional_edges(
        "crop_agent",
        route_after_crop,
        {
            "continue": "advisory_agent",
            "stop": END
        }
    )

    graph.add_edge("advisory_agent", END)

    return graph.compile()
