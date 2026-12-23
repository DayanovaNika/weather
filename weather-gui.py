import customtkinter

class WeatherApp(customtkinter.CTk):
    def __init__(self):
        super().__init__()

        self.title("weather")
        self.geometry("450x600")

        self.city_entry = customtkinter.CTkEntry(self, placeholder_text="введите город:")
        self.city_entry.pack()
        self.button = customtkinter.CTkButton(self, text="my button", command = self.print_weather)
        self.button.pack()

    def print_weather(self):
        print(self.city_entry.get())

# if __name__ == "__weather-gui__":
#     # my_weather_handler = WeatherHandler(os.getenv("WEATHER_KEY"))
#     my_weather_app = WeatherApp()
#     # my_weather_app.runner()
#     my_weather_app.mainloop()

my_weather_app = WeatherApp()
my_weather_app.mainloop()