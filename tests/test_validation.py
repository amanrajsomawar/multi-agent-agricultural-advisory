
from src.tools.soil_tool import analyze_soil
from src.tools.weather_tool import analyze_weather
from src.tools.crop_tool import recommend_crops


def run_validation_test(name, test_function):
    try:
        test_function()
        print(f"{name}: FAILED (Invalid input was accepted)")
        return False

    except ValueError as error:
        print(f"{name}: PASSED (Invalid input correctly rejected)")
        return True

    except Exception as error:
        print(f"{name}: FAILED (Unexpected error: {error})")
        return False


def test_invalid_ph():
    analyze_soil(90, 45, 60, 15)


def test_negative_nitrogen():
    analyze_soil(-10, 45, 60, 6.5)


def test_invalid_phosphorus():
    analyze_soil(90, 250, 60, 6.5)


def test_invalid_humidity():
    analyze_weather(28, 120, 100)


def test_negative_rainfall():
    analyze_weather(28, 65, -20)


def test_invalid_temperature():
    analyze_weather(100, 65, 120)


def test_invalid_crop_input():
    recommend_crops(90, 45, 60, 6.5, 28, 150, 120)


def test_text_input():
    analyze_soil("high", 45, 60, 6.5)


def test_excessive_potassium():
    analyze_soil(90, 45, 350, 6.5)


def test_invalid_crop_ph():
    recommend_crops(90, 45, 60, -2, 28, 65, 120)


if __name__ == "__main__":

    print("\nAGRICULTURAL INPUT VALIDATION TESTS\n")

    tests = [
        ("Invalid soil pH", test_invalid_ph),
        ("Negative nitrogen", test_negative_nitrogen),
        ("Excessive phosphorus", test_invalid_phosphorus),
        ("Humidity above 100%", test_invalid_humidity),
        ("Negative rainfall", test_negative_rainfall),
        ("Invalid temperature", test_invalid_temperature),
        ("Invalid crop humidity", test_invalid_crop_input),
        ("Text instead of number", test_text_input),
        ("Excessive potassium", test_excessive_potassium),
        ("Invalid crop soil pH", test_invalid_crop_ph)
    ]

    passed = 0

    for name, test in tests:
        if run_validation_test(name, test):
            passed += 1

    print("\n------------------------------")
    print(f"Validation tests passed: {passed}/10")
    print("------------------------------")
