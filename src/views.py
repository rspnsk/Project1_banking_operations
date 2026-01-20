import json

from src.utils import (
    get_card_with_spend,
    get_data_time,
    get_path_and_period,
    get_time_for_greeting,
    top_transactions_by_payment,
)
from src.utils_api import get_currency_rates, get_stock_prices


def main_info(date_time: str) -> str:
    """
    Главная функция, принимает на вход строку с датой и временем в формате
    YYYY-MM-DD HH:MM:SS и возвращающую JSON-ответ
    2018-05-20 15:30:00
    """

    # Срез данных для анализа в определенном диапазоне
    time_period = get_data_time(date_time)
    filtered_df = get_path_and_period("../data/operations.xlsx", time_period)

    # 1. Приветствие
    greeting = get_time_for_greeting()

    # 2. По каждой карте
    cards = get_card_with_spend(filtered_df)

    # 3. Топ-5 транзакций
    top_transaction = top_transactions_by_payment(filtered_df)

    # 4. Курс валют
    # currency_rates = get_currency_rates()

    currency_rates = [
        {"currency": "USD", "rate": get_currency_rates("USD")},
        {"currency": "EUR", "rate": get_currency_rates("EUR")},
    ]

    # 5. Стоимость акций из S&P500
    # stock_prices = get_stock_prices()
    stock_prices = [
        {"stock": "AAPL", "price": get_stock_prices("AAPL")},
        {"stock": "AMZN", "price": get_stock_prices("AMZN")},
        {"stock": "GOOGL", "price": get_stock_prices("GOOGL")},
        {"stock": "MSFT", "price": get_stock_prices("MSFT")},
        {"stock": "TSLA", "price": get_stock_prices("TSLA")},
    ]

    data = {
        "greeting": greeting,
        "cards": cards,
        "top_transaction": top_transaction,
        "currency_rates": currency_rates,
        "stock_prices": stock_prices
    }
    json_data = json.dumps(data, ensure_ascii=False, indent=4)
    return json_data
