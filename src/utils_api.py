import os
from dotenv import load_dotenv
import requests
import json
from typing import Dict, Any, List

load_dotenv()

# Файл с настройками пользователя
USER_SETTINGS_FILE = "../data/user_settings.json"

# Токены для доступа к сервисам (API-ключи)
api_key_layer = os.getenv("APILAYER_API_KEY")
api_key_alpha_vantage = os.getenv("ALPHA_VANTAGE_API_KEY")


def get_user_settings() -> Dict[str, List[str]]:
    """
    Получает валюты и акции из файла настроек.
    """
    with open(USER_SETTINGS_FILE, 'r') as settings_file:
        return json.load(settings_file)

def get_currency_rates(base_currency: str = 'RUB') -> List[Dict[str, Any]]:
    """
    Запрашивает курсы валют через API сервиса Apilayer.
    """
    currencies = get_user_settings()['user_currencies']
    currency_codes = ','.join(currencies)

    url = f"https://api.apilayer.com/exchangerates_data/latest?base={base_currency}&symbols={currency_codes}"
    headers = {"apikey": api_key_layer}

    response = requests.get(url, headers=headers)
    rates = response.json()

    # Составляем ответ, и делаем обратное преобразование ставки:
    # считаем, сколько рублей за единицу валюты
    currency_rates = [
        {"currency": curr, "rate": round(1 / rate, 2)}
        for curr, rate in rates['rates'].items()
    ]

    return currency_rates

def get_stock_prices() -> List[Dict[str, Any]]:
    """
    Запрашивает котировки акций через API Alphavantage.
    """
    stocks = get_user_settings()['user_stocks']
    stock_prices = []

    for ticker in stocks:
        url = f"https://www.alphavantage.co/query?function=GLOBAL_QUOTE&symbol={ticker}&apikey={api_key_alpha_vantage}"
        try:
            response = requests.get(url)
            response.raise_for_status()  # Генерирует исключение, если статус HTTP отличается от успеха
            quote = response.json()

            # Проверяем наличие необходимого ключа
            global_quote = quote.get('Global Quote')
            if global_quote:
                price = float(global_quote['05. price'])
                stock_prices.append({"stock": ticker, "price": price})
            else:
                print(f"Данные по акции '{ticker}' не найдены.")
        except requests.RequestException as e:
            print(f"Ошибка при запросе данных по акции '{ticker}': {e}")

    return stock_prices

# def get_financial_data() -> Dict[str, List[Dict[str, Any]]]:
#     """
#     Возвращает финансовые данные: курсы валют и котировки акций.
#     """
#     financial_data = {
#         "currency_rates": get_currency_rates(),
#         "stock_prices": get_stock_prices()
#     }
#     return financial_data
#
# if __name__ == "__main__":
#     financial_data = get_financial_data()
#     print(json.dumps(financial_data, indent=4))
