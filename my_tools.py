import requests
import os
from dotenv import load_dotenv

load_dotenv()

weather_key = os.getenv("FREE_WEATHER_API_KEY")
news_key = os.getenv("FREE_NEWS_API_KEY")

def get_weather(city):
    url = "https://api.openweathermap.org/data/2.5/weather"
    params = {"q": city, "units": "metric", "appid": weather_key }
    
    response = requests.get(url, params=params)
    data = response.json()

    temperature = data["main"]["temp"]
    humidity = data["main"]["humidity"]
    description = data["weather"][0]["description"]

    result = f"description: {description} , temperature: {temperature} , humidity: {humidity} "
    
    return result
    

def get_news(country):
    url = "https://newsapi.org/v2/everything"
    params = {"q": country , "apiKey": news_key }
    
    response = requests.get(url, params=params)
    data = response.json()
    print(data)
    if not data["articles"]:
       return "No articles found for that country."

    title = data["articles"][0]["title"]
    description = data["articles"][0]["description"]
    source_name = data["articles"][0]["source"]["name"]

    result = f"Title: {title} , Description: {description} , Source Name : {source_name}"

    return result


tools = [
    {
    "type": "function",
    "function": {
        "name": "get_weather",
        "description": "Get the current weather for a given city",
        "parameters": {
            "type": "object",
            "properties": {
                "city": {
                    "type": "string",
                    "description": "The city name, e.g. Pune"
                }
            },
            "required": ["city"]
        }
    }
},
{
    "type": "function",
    "function": {
        "name": "get_news",
        "description": "Gets the current news for a country using this function",
        "parameters": {
            "type": "object",
            "properties":{
                "country": {
                    "type":"string",
                    "description": "The name of the country, e.g. India, japan , china etc"
                }
            },
            "required":["country"]
        }
    }
}
]

available_tools = {
    "get_weather": get_weather,
    "get_news" : get_news
}