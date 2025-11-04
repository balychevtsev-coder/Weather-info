import requests
from dotenv import load_dotenv
import os

load_dotenv()
API_KEY = os.getenv("API_KEY")

def get_current_weather(city: str=None, latitude: float=None, longitude: float=None) -> dict:
    if city:
        print(f"Getting weather for {city}")
        latitude, longitude = get_coordinates(city)
        weather = get_weather_by_coordinates(latitude, longitude)
        return weather

    elif latitude and  longitude:
        print(f"Getting weather for latitude {latitude} and longitude {longitude}")
        return get_weather_by_coordinates(latitude, longitude)

def get_coordinates(city: str) -> tuple:
    url = f"http://api.openweathermap.org/geo/1.0/direct?q={city}&appid={API_KEY}"
    response = requests.get(url)
    if response.status_code != 200:
        print(f"Failed to get coordinates for {city}")
        return None
    return response.json()[0]["lat"], response.json()[0]["lon"]

def get_weather_by_coordinates(latitude: float, longitude: float) -> dict:
    url=f"https://api.openweathermap.org/data/2.5/weather?lat={latitude}&lon={longitude}&appid={API_KEY}&units=metric"
    response = requests.get(url)
    if response.status_code != 200:
        print(f"Failed to get weather for latitude {latitude} and longitude {longitude}")
        return None
    return response.json()

if __name__ == "__main__":
    city=input("Введите город: ")
    weather = get_current_weather(city)
    print(f"Погода в {weather['name']}: {weather['main']['temp']}°C, {weather['weather'][0]['description']}")
