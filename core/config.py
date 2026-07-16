import os
from dotenv import load_dotenv

load_dotenv()

weather_key = os.getenv("FREE_WEATHER_API_KEY")
news_key = os.getenv("FREE_NEWS_API_KEY")