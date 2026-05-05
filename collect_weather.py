import requests
import pandas as pd
from datetime import datetime, timedelta

# >>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>
# !!! ЗАРЕГИСТРИРУЙСЯ НА OPENWEATHERMAP.ORG И ВСТАВЬ СВОЙ КЛЮЧ !!!
# Регистрация: https://home.openweathermap.org/users/sign_up
# API ключ придет на почту через ~10 минут
API_KEY = "4321970df680c25fd2df81ebb12c13e9"
# <<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<

cities = [
    {"name": "Moscow", "lat": 55.7558, "lon": 37.6173},
    {"name": "London", "lat": 51.5074, "lon": -0.1278},
    {"name": "New York", "lat": 40.7128, "lon": -74.0060},
    {"name": "Tokyo", "lat": 35.6895, "lon": 139.6917},
    {"name": "Sydney", "lat": -33.8688, "lon": 151.2093},
    {"name": "Cape Town", "lat": -33.9249, "lon": 18.4241},
]

def get_weather(city_name, lat, lon):
    """Получает текущую погоду для города"""
    url = f"http://api.openweathermap.org/data/2.5/weather?lat={lat}&lon={lon}&appid={API_KEY}&units=metric"
    try:
        response = requests.get(url)
        data = response.json()
        return {
            'city': city_name,
            'datetime': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            'temperature': data['main']['temp'],
            'feels_like': data['main']['feels_like'],
            'humidity': data['main']['humidity'],
            'pressure': data['main']['pressure'],
            'wind_speed': data['wind']['speed'],
            'description': data['weather'][0]['description']
        }
    except Exception as e:
        print(f"Ошибка для {city_name}: {e}")
        return None

if __name__ == "__main__":
    print("Собираем данные о погоде...")
    weather_data = []
    
    for city in cities:
        print(f"  {city['name']}...")
        data = get_weather(city['name'], city['lat'], city['lon'])
        if data:
            weather_data.append(data)
    
    if weather_data:
        df = pd.DataFrame(weather_data)
        df.to_csv('weather_data.csv', index=False)
        print(f"\n✅ Сохранено {len(df)} записей в 'weather_data.csv'")
        print(df)
    else:
        print("❌ Не удалось собрать данные")