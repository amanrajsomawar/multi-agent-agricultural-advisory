
import math


def analyze_soil(nitrogen, phosphorus, potassium, soil_ph):
    """
    Analyze soil nutrient levels and pH with input validation.
    """

    values = {
        "Nitrogen": nitrogen,
        "Phosphorus": phosphorus,
        "Potassium": potassium,
        "Soil pH": soil_ph
    }

    # Validate inputs
    for name, value in values.items():
        if not isinstance(value, (int, float)) or isinstance(value, bool):
            raise ValueError(f"{name} must be a numeric value.")

        if not math.isfinite(value):
            raise ValueError(f"{name} must be a finite number.")

    # Validate acceptable ranges
    if not 0 <= nitrogen <= 300:
        raise ValueError("Nitrogen must be between 0 and 300.")

    if not 0 <= phosphorus <= 200:
        raise ValueError("Phosphorus must be between 0 and 200.")

    if not 0 <= potassium <= 300:
        raise ValueError("Potassium must be between 0 and 300.")

    if not 0 <= soil_ph <= 14:
        raise ValueError("Soil pH must be between 0 and 14.")

    recommendations = []

    # Nitrogen analysis
    if nitrogen < 50:
        recommendations.append(
            "Low nitrogen: nitrogen supplementation may be needed."
        )
    elif nitrogen > 150:
        recommendations.append(
            "High nitrogen: avoid excessive nitrogen fertilizers."
        )
    else:
        recommendations.append(
            "Nitrogen level is within the defined range."
        )

    # Phosphorus analysis
    if phosphorus < 25:
        recommendations.append(
            "Low phosphorus: phosphorus supplementation may be needed."
        )
    elif phosphorus > 100:
        recommendations.append(
            "High phosphorus: avoid excessive phosphorus fertilizers."
        )
    else:
        recommendations.append(
            "Phosphorus level is within the defined range."
        )

    # Potassium analysis
    if potassium < 50:
        recommendations.append(
            "Low potassium: potassium supplementation may be needed."
        )
    elif potassium > 150:
        recommendations.append(
            "High potassium: avoid excessive potassium fertilizers."
        )
    else:
        recommendations.append(
            "Potassium level is within the defined range."
        )

    # Soil pH analysis
    if soil_ph < 5.5:
        recommendations.append("Soil is acidic.")
    elif soil_ph > 7.5:
        recommendations.append("Soil is alkaline.")
    else:
        recommendations.append("Soil pH is within the defined range.")

    return {
        "nitrogen": nitrogen,
        "phosphorus": phosphorus,
        "potassium": potassium,
        "soil_ph": soil_ph,
        "recommendations": recommendations
    }
