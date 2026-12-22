# ============================================
# PyQt5 WeatherApp
# GitHub: https://github.com/sulfurpooper/WeatherApp
# Author: sulfurpooper
# ============================================
import os
import sys
import requests 
from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QLineEdit, QPushButton, QVBoxLayout
from PyQt5.QtCore import Qt

class WeatherApp(QWidget):
    def __init__(self):
        super().__init__()
        self.city_name = QLabel("Enter City Name", self)
        self.city_input = QLineEdit(self)
        self.weather_button = QPushButton("Get Weather", self)
        self.describe_label = QLabel(self)
        self.time_label = QLabel(self)
        self.data = None
        self.initUI()
    
    def initUI(self):
        self.setWindowTitle("Weather App")
        self.setFixedSize(500, 600)
        vbox = QVBoxLayout()

        vbox.addWidget(self.city_name)
        vbox.addWidget(self.city_input)
        vbox.addWidget(self.weather_button)
        vbox.addWidget(self.describe_label)
        vbox.addWidget(self.time_label)

        self.setLayout(vbox)

        self.city_name.setAlignment(Qt.AlignCenter)
        self.city_input.setAlignment(Qt.AlignCenter)
        self.describe_label.setAlignment(Qt.AlignCenter)
        self.time_label.setAlignment(Qt.AlignCenter)

        self.time_label.setObjectName("time_label")
        self.city_name.setObjectName("city_name")
        self.city_input.setObjectName("city_input")
        self.weather_button.setObjectName("weather_button")
        self.describe_label.setObjectName("describe_label")

        self.setStyleSheet("""
        QLabel{
        font-family: Arial;
        font-size: 30px;
        }
        QLineEdit{
        font-family: Arial;
        font-size: 30px;
        padding: 15px;
        }
        QPushButton{
        font-family: Arial;
        font-size: 30px;
        }
        """)

        self.weather_button.clicked.connect(self.get_weather)

    def get_weather(self):
        city = self.city_input.text().capitalize().strip()
        words = city.split()
        valid = True
        api_key = os.getenv("WEATHER_API_KEY")

        if not api_key:
            self.describe_label.setText("API key not configured!")
            return
        
        for word in words:
            if not word.isalpha():
                valid = False
                break
        
        if not valid:
            self.describe_label.setText(f"Input should consist only of letters ")
        else:
            self.request = requests.get(f"https://api.weatherapi.com/v1/forecast.json?key={api_key}&q={city}&days=3&aqi=no&alerts=yes")
            self.data = self.request.json()
            if "error" in self.data:
                view_message = self.data["error"]["message"] # message
                api_error_code = self.data["error"]["code"] # error code
                self.describe_label.setText(f"Code: {api_error_code}\nMessage:\n{view_message}")
            else:
                self.describe_weather()
    
    def describe_weather(self):
        local_time = self.data["location"]["localtime"]
        hour_minute = local_time[11:16]
        city = self.data["location"]["name"]
        is_day = self.data["current"]["is_day"]
        if is_day == 1:
            day_night = "Day"
        else:
            day_night = "Night"
        country = self.data["location"]["country"]
        humidity = self.data["current"]["humidity"]
        uv = self.data["current"]["uv"]
        condition = self.data["current"]["condition"]["text"]
        wind = self.data["current"]["wind_kph"]
        direction = self.data["current"]["wind_dir"]
        tempeture = self.data["current"]["temp_c"]

        self.describe_label.setText(f"\n{tempeture}°C\n{city}/{country}\n{hour_minute} {day_night}\n{condition}\
                                    \nWind Speed: {wind} Km/h\nWind Direction: {direction}\nHumidity: {humidity}%\nUV: {uv}")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    weather_app = WeatherApp()
    weather_app.show()
    sys.exit(app.exec_())
