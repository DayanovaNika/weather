import customtkinter
import requests
import os
from dotenv import load_dotenv
load_dotenv()

API_KEY = os.getenv("WEATHER_KEY")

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

        
class WeatherApp(customtkinter.CTk):
    def __init__(self):
        super().__init__()

        self.title("weather")
        self.geometry("450x600")
        self.weatherHandler = WeatherHandler(API_KEY)

        self.city_entry = customtkinter.CTkEntry(self, placeholder_text="введите город:")
        self.city_entry.pack()
        self.button = customtkinter.CTkButton(self, text="my button", command = self.get_weather)
        self.button.pack()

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

    def get_weather(self):
        self.data = self.weatherHandler.get_weather(self.city_entry.get())
        self.print_weather(self.data)

# if __name__ == "__weather-gui__":
#     # my_weather_handler = WeatherHandler(os.getenv("WEATHER_KEY"))
#     my_weather_app = WeatherApp()
#     # my_weather_app.runner()
#     my_weather_app.mainloop()

my_weather_app = WeatherApp()
my_weather_app.mainloop()