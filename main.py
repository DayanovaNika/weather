import os
from dotenv import load_dotenv
import requests
load_dotenv()

API_KEY = os.getenv("WEATHER_KEY")    

weather_url = "https://api.weatherapi.com/v1/current.json"
test_url = "http://localhost:8001"
def get_weather(city_name):    
    weather_params = {
        "key": API_KEY,
        "q": city_name
    }
    response_weather = requests.get(weather_url, params=weather_params, timeout=10)
    code = response_weather.status_code

    if code == 400:
        raise ValueError("Ошибка: город не найден или неверный запрос")
    elif code == 401: 
        raise PermissionError("Ошибка: неверный API-ключ")
    elif code == 403: 
        raise PermissionError("Ошибка: доступ запрещён")
    elif code != 200:
        raise ValueError(f"Ошибка: {code}")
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


    try:
        current = get_weather(city_name)
    except requests.exceptions.Timeout:
        print("Сервер не отвечает")
    except requests.exceptions.ConnectionError:
        print("Плохое соединение")
    except KeyError as error:
        print(f"В ответе нет нужного значения: {error}")
    except ValueError as error:
        print(error)
    else:
        print_weather(current)
    finally:
        print("Попробуйте позже")

