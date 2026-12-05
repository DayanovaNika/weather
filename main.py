import os
from dotenv import load_dotenv
import requests
load_dotenv()

API_KEY = os.getenv("WEATHER_KEY")    

weather_url = "https://api.weatherapi.com/v1/current.json"

def get_weather(city_name):    
    weather_params = {
        "key": API_KEY,
        "q": city_name
    }
    response_weather = requests.get(weather_url, params=weather_params)
    return response_weather.json()

def print_weather(data):
    print(f'city: {data["location"]["name"]}')
    print(f'temp: {data["current"]["temp_c"]}')
    print(f'temp feels like: {data["current"]["feelslike_c"]}')
    print(f'wind kph: {data["current"]["wind_kph"]}')
    print(f'wind dir: {data["current"]["wind_dir"]}')
    print(f'chance of rain: {data["current"]["chance_of_rain"]}')
    print(f'chance of snow: {data["current"]["chance_of_snow"]}')
    print(f'humidity: {data["current"]["humidity"]}')
    print(f'cloudy: {data["current"]["cloud"]}')

while True:
    city_name = input("city: ").lower()
    if city_name == "выход":
        break
    current = get_weather(city_name)
    print_weather(current)
