
import math


def analyze_weather(temperature, humidity, rainfall):
    """
    Analyze weather conditions with input validation.
    """

    values = {
        "Temperature": temperature,
        "Humidity": humidity,
        "Rainfall": rainfall
    }

    # Validate numeric inputs
    for name, value in values.items():
        if not isinstance(value, (int, float)) or isinstance(value, bool):
            raise ValueError(f"{name} must be a numeric value.")

        if not math.isfinite(value):
            raise ValueError(f"{name} must be a finite number.")

    # Validate acceptable ranges
    if not -10 <= temperature <= 60:
        raise ValueError("Temperature must be between -10 and 60°C.")

    if not 0 <= humidity <= 100:
        raise ValueError("Humidity must be between 0 and 100%.")

    if not 0 <= rainfall <= 1000:
        raise ValueError("Rainfall must be between 0 and 1000 mm.")

    recommendations = []

    # Temperature analysis
    if temperature > 35:
        recommendations.append(
            "High temperature: heat stress risk for crops."
        )
    elif temperature < 15:
        recommendations.append(
            "Low temperature: cold stress risk for crops."
        )
    else:
        recommendations.append(
            "Temperature is within the defined range."
        )

    # Humidity analysis
    if humidity > 80:
        recommendations.append(
            "High humidity: increased fungal disease risk."
        )
    elif humidity < 30:
        recommendations.append(
            "Low humidity: increased moisture stress risk."
        )
    else:
        recommendations.append(
            "Humidity is within the defined range."
        )

    # Rainfall analysis
    if rainfall > 200:
        recommendations.append(
            "Heavy rainfall: drainage and waterlogging precautions."
        )
    elif rainfall < 30:
        recommendations.append(
            "Low rainfall: irrigation may be required."
        )
    else:
        recommendations.append(
            "Rainfall is within the defined range."
        )

    return {
        "temperature": temperature,
        "humidity": humidity,
        "rainfall": rainfall,
        "recommendations": recommendations
    }
