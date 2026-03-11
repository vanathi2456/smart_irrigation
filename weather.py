import requests

API_KEY = "ae66af53951ff4d67afe84fe5ff19919"
CITY = "Coimbatore"

def get_weather():

    url = f"https://api.openweathermap.org/data/2.5/weather?q={CITY}&appid={API_KEY}&units=metric"

    response = requests.get(url)
    data = response.json()

    temperature = data["main"]["temp"]
    humidity = data["main"]["humidity"]
    rain = data.get("rain", {}).get("1h", 0)

    return temperature, humidity, rain