
from typing import TypedDict, Optional, List, Dict, Any


class AgriculturalState(TypedDict, total=False):
    # User inputs
    nitrogen: float
    phosphorus: float
    potassium: float
    soil_ph: float
    temperature: float
    humidity: float
    rainfall: float

    # Agent outputs
    soil_analysis: Dict[str, Any]
    weather_analysis: Dict[str, Any]
    crop_recommendations: List[str]
    final_advisory: str

    # Workflow tracking
    agent_logs: List[str]
    errors: List[str]

    # Human approval
    requires_approval: bool
    approved: Optional[bool]
