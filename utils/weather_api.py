
import requests


def get_karachi_weather():

    url = "https://api.open-meteo.com/v1/forecast"

    params = {
        "latitude": 24.8607,
        "longitude": 67.0011,
        "current": "temperature_2m,relative_humidity_2m,precipitation,rain",
        "timezone": "Asia/Karachi"
    }

    try:
        response = requests.get(
            url,
            params=params,
            timeout=15
        )

        response.raise_for_status()

        data = response.json()
        current = data["current"]

        return {
            "temperature": current["temperature_2m"],
            "humidity": current["relative_humidity_2m"],
            "precipitation": current["precipitation"],
            "rain": current["rain"],
            "time": current["time"]
        }

    except requests.RequestException as error:
        print("Weather API Error:", error)
        return None

    except (KeyError, ValueError) as error:
        print("Invalid weather data:", error)
        return None


if __name__ == "__main__":

    weather = get_karachi_weather()

    if weather:
        print("\n===== KARACHI LIVE WEATHER =====")
        print("Time:", weather["time"])
        print("Temperature:", weather["temperature"], "°C")
        print("Humidity:", weather["humidity"], "%")
        print("Precipitation:", weather["precipitation"], "mm")
        print("Rain:", weather["rain"], "mm")
