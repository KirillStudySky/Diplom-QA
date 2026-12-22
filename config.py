import os
from dotenv import load_dotenv

load_dotenv()


class Config:
    UI_BASE_URL: str = "https://kinopoisk.ru"
    API_BASE_URL: str = "https://api.poiskkino.dev/v1.5"
    API_TOKEN: str = os.getenv("API_TOKEN", "")
    TIMEOUT: int = 15
