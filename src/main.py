import json

import pandas as pd

from reports import spending_by_category
from services import search_transactions
from views import main_info

if __name__ == "__main__":
    # Главная
    print("Привет! Добро пожаловать в программу работы с банковскими транзакциями.")
    users_input_date = input("Введите дату для анализа в формате YYYY-MM-DD HH:MM:SS:\n")
    print(main_info(users_input_date))

    # Сервисы. Простой поиск
    path_to = "../data/operations.xlsx"
    word_for_search = input("Введите строку для поиска в описании или категории:\n")
    result = search_transactions(path_to, word_for_search)
    print(json.dumps(result, ensure_ascii=False, indent=4))

    # Отчеты. Траты по категории
    transactions = pd.read_excel('../data/operations.xlsx', engine='openpyxl')
    users_input_category = input("Введите название категории:\n")
    users_input_category_date = input("Введите дату в формате YYYY-MM-DD:\n")
    result = spending_by_category(transactions, category=users_input_category,
                                  date=users_input_category_date)
    print(result)
