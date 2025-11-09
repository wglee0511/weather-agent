import requests

def get_weather(city: str) -> str:
    """
    Gets the current weather for a given city using the Open-Meteo API.
    """
    print(f"--- Getting real weather data for {city} from Open-Meteo ---")

    # 1. Geocoding: Convert city name to latitude and longitude
    geocoding_url = "https://geocoding-api.open-meteo.com/v1/search"
    geo_params = {'name': city, 'count': 1, 'language': 'en', 'format': 'json'}

    try:
        geo_response = requests.get(geocoding_url, params=geo_params)
        geo_response.raise_for_status()  # Raise an exception for bad status codes (4xx or 5xx)
        geo_data = geo_response.json()

        if not geo_data.get('results'):
            return f"Could not find location: {city}. Please be more specific."

        location = geo_data['results'][0]
        latitude = location['latitude']
        longitude = location['longitude']
        name = location.get('name', city)
        country = location.get('country', '')

    except requests.exceptions.RequestException as e:
        return f"Failed to connect to geocoding service: {e}"
    except (KeyError, IndexError):
        return f"Could not parse geocoding data for {city}"

    # 2. Weather Forecast: Get weather using coordinates
    weather_url = "https://api.open-meteo.com/v1/forecast"
    weather_params = {
        'latitude': latitude,
        'longitude': longitude,
        'current_weather': True
    }

    try:
        weather_response = requests.get(weather_url, params=weather_params)
        weather_response.raise_for_status()
        weather_data = weather_response.json()

        current_weather = weather_data['current_weather']
        temperature = current_weather['temperature']
        windspeed = current_weather['windspeed']
        
        return (f"The current weather in {name}, {country} is {temperature}°C "
                f"with a wind speed of {windspeed} km/h.")

    except requests.exceptions.RequestException as e:
        return f"Failed to connect to weather service: {e}"
    except KeyError:
        return f"Could not parse weather data for {name}"