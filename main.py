import os
from dotenv import load_dotenv
import requests
load_dotenv()

# API_KEY = os.getenv("WEATHER_KEY")    
# test_url = "http://localhost:8001"

class WeatherHandler:
    weather_url = "https://api.weatherapi.com/v1/current.json"
    def __init__(self, key):
        self.key = key

    def get_weather(self, city_name):    
        weather_params = {
            "key": self.key,
            "q": city_name
        }
        response_weather = requests.get(self.weather_url, params=weather_params, timeout=10)
        code = response_weather.status_code
        self.error_handler(code)
        return response_weather.json()

    def error_handler(self, code):
        if code == 400:
            raise ValueError("Ошибка: город не найден или неверный запрос")
        elif code == 401: 
            raise PermissionError("Ошибка: неверный API-ключ")
        elif code == 403: 
            raise PermissionError("Ошибка: доступ запрещён")
        elif code != 200:
            raise ValueError(f"Ошибка: {code}")


class WeatherApp:
    def __init__(self, weather_handler):
        self.weather_handler = weather_handler

    def print_weather(self, data):
        print(f'city: {data["location"]["name"]}')
        print(f'temp: {data["current"]["temp_c"]}')
        print(f'temp feels like: {data["current"]["feelslike_c"]}')
        print(f'wind kph: {data["current"]["wind_kph"]}')
        print(f'wind dir: {data["current"]["wind_dir"]}')
        print(f'chance of rain: {data["current"]["chance_of_rain"]}')
        print(f'chance of snow: {data["current"]["chance_of_snow"]}')
        print(f'humidity: {data["current"]["humidity"]}')
        print(f'cloudy: {data["current"]["cloud"]}')

    def runner(self):
        while True:
            city_name = input("city: ").lower()
            if city_name == "выход":
                break

            try:
                current = self.weather_handler.get_weather(city_name)
            except requests.exceptions.Timeout:
                print("Сервер не отвечает")
            except requests.exceptions.ConnectionError:
                print("Плохое соединение")
            except KeyError as error:
                print(f"В ответе нет нужного значения: {error}")
            except ValueError as error:
                print(error)
            else:
                self.print_weather(current)
            # finally:
            #     print("Попробуйте позже")

if __name__ == "__main__":
    my_weather_handler = WeatherHandler(os.getenv("WEATHER_KEY"))
    my_weather_app = WeatherApp(my_weather_handler)
    my_weather_app.runner()