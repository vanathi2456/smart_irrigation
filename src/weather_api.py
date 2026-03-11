import requests

API_KEY="YOUR_API_KEY"

def get_weather(city):

    url=f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}"

    response=requests.get(url)

    data=response.json()

    temperature=data["main"]["temp"]-273

    humidity=data["main"]["humidity"]

    return temperature,humidity