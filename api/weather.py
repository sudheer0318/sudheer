import requests

def get_weather(city, api_key):
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"
    response = requests.get(url)
    data = response.json()

    if response.status_code == 200:
        weather = data['weather'][0]['description']
        temperature = data['main']['temp']
        humidity = data['main']['humidity']
        wind = data['wind']['speed']

        print(f"\nWeather in {city}:\n")
        print(f"🌤️  Condition: {weather}")
        print(f"🌡️  Temperature: {temperature}°C")
        print(f"💧 Humidity: {humidity}%")
        print(f"🌬️  Wind Speed: {wind} m/s")
    else:
        print("\n❌ City not found or invalid API key!")

# Replace with your OpenWeatherMap API key
API_KEY = "your_api_key_here"

city_name = input("Enter city name: ")
get_weather(city_name, API_KEY)
