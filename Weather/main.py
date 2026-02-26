import requests
import os
from dotenv import load_dotenv

load_dotenv()

url="https://api.openweathermap.org/data/2.5/weather"
api_key=os.getenv("OPENWEATHER_API_KEY")

city=input("Enter the city name:")

params={"q":city,"appid":api_key,"units":"metric"}
response=requests.get(url,params=params)

if response.status_code==200:
    data=response.json()
    temp=data['main'].get("temp", "N/A")
    humidity=data['main'].get("humidity", "N/A")
    sea_level=data['main'].get("sea_level", "N/A")
    windspeed=data['wind'].get("speed", "N/A")

print(f"""information of {city}:
🌡️  Temperatue :{temp}°C
💧 Humidity: {humidity}%
🌪️  Wind speed: {windspeed}m/s
⛰️  Sea Level: {sea_level}""")