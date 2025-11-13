import requests

def get_weather(city, api_key):
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"
    response = requests.get(url)
    data = response.json()
    
    if data.get('cod') != 200:
        return f"Error: {data.get('message', 'Cannot retrieve data')}"
    
    weather = data['weather'][0]['description']
    temperature = data['main']['temp']
    humidity = data['main']['humidity']
    wind_speed = data['wind']['speed']

    return (
        f"Weather in {city}:\n"
        f"- Description: {weather}\n"
        f"- Temperature: {temperature}°C\n"
        f"- Humidity: {humidity}%\n"
        f"- Wind Speed: {wind_speed} m/s"
    )

if __name__ == "__main__":
    API_KEY = "your_openweathermap_api_key_here"
    city = input("Enter a city: ")
    print(get_weather(city, API_KEY))
