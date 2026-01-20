import os
from typing import Any

import requests
import yfinance as yf
from dotenv import load_dotenv

load_dotenv()

# Файл с настройками пользователя
USER_SETTINGS_FILE = "../data/user_settings.json"

# Токены для доступа к сервисам (API-ключи)
api_key_layer = os.getenv("APILAYER_API_KEY")
# api_key_alpha_vantage = os.getenv("ALPHA_VANTAGE_API_KEY")


def get_currency_rates(currency: str) -> Any:
    """ Функция получение курса валют."""
    url = f"https://api.apilayer.com/exchangerates_data/latest?symbols=RUB&base={currency}"
    response = requests.get(url, headers={"apikey": api_key_layer}, timeout=40)
    response_data = response.json()
    # logger.info(f"{response_data["rates"]["RUB"]}")
    return response_data["rates"]["RUB"]

# print(get_currency_rates('USD'))


def get_stock_prices(stock: str) -> Any:
    """Функция получает акции с помощью Yahoo Finance"""
    try:
        # Создаем объект Ticker
        stock_data = yf.Ticker(stock)
        # Получаем информацию о цене акций
        # history = stock_data.history(period="1mo")
        # Выводим текущую рыночную цену
        current_price = stock_data.info['regularMarketPrice']
        return current_price
    except Exception as e:
        print(f"Произошла ошибка при получении данных для акции {stock}: {e}")
        return None
