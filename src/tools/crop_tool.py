
import math


def recommend_crops(
    nitrogen, phosphorus, potassium,
    soil_ph, temperature, humidity, rainfall
):
    """
    Recommend crops after validating soil and weather inputs.
    """

    values = {
        "Nitrogen": (nitrogen, 0, 300),
        "Phosphorus": (phosphorus, 0, 200),
        "Potassium": (potassium, 0, 300),
        "Soil pH": (soil_ph, 0, 14),
        "Temperature": (temperature, -10, 60),
        "Humidity": (humidity, 0, 100),
        "Rainfall": (rainfall, 0, 1000)
    }

    # Validate all inputs
    for name, (value, minimum, maximum) in values.items():

        if not isinstance(value, (int, float)) or isinstance(value, bool):
            raise ValueError(f"{name} must be numeric.")

        if not math.isfinite(value):
            raise ValueError(f"{name} must be a finite number.")

        if not minimum <= value <= maximum:
            raise ValueError(
                f"{name} must be between {minimum} and {maximum}."
            )

    crops = []

    # Rice suitability
    if 5.5 <= soil_ph <= 7.5 and rainfall >= 100 and temperature >= 20:
        crops.append("Rice")

    # Wheat suitability
    if 6 <= soil_ph <= 7.5 and 15 <= temperature <= 30:
        crops.append("Wheat")

    # Maize suitability
    if 5.5 <= soil_ph <= 7.5 and 18 <= temperature <= 35:
        crops.append("Maize")

    # Cotton suitability
    if 5.5 <= soil_ph <= 8 and temperature >= 21 and rainfall >= 50:
        crops.append("Cotton")

    # Groundnut suitability
    if 5.5 <= soil_ph <= 7.5 and temperature >= 20 and rainfall >= 50:
        crops.append("Groundnut")

    if not crops:
        crops.append(
            "No suitable crop identified using current rules."
        )

    return crops
