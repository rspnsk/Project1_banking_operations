import functools
import logging
from datetime import datetime, timedelta

import pandas as pd

logger = logging.getLogger('reports')
file_handler = logging.FileHandler(
    'C:/Users/Юрий/PycharmProjects/Project1_banking_operations/logs/reports.log',
    mode='w', encoding='utf-8')
file_formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
file_handler.setFormatter(file_formatter)
logger.addHandler(file_handler)
logger.setLevel(logging.DEBUG)


def save_report_to_file(filename=None):
    """
    Декоратор для сохранения результатов функции в файл.
    Если filename не задан, создается файл по умолчанию.
    """

    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            result = func(*args, **kwargs)

            # Определяем имя файла для сохранения
            if filename is None:
                timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
                default_filename = f'report_{timestamp}.csv'
            else:
                default_filename = filename

            # Записываем результат в CSV-файл
            result.to_csv(default_filename, index=False)
            print(f"Отчет сохранен в файл: {default_filename}")
            return result

        return wrapper

    return decorator


#  Реализуем функцию отчета.
@save_report_to_file()  # Без параметра, файл будет сгенерирован автоматически
def spending_by_category(transactions: pd.DataFrame, category: str, date: str = None) -> pd.DataFrame:
    """
    Функция возвращает траты по заданной категории за последние три месяца от указанной даты.
    """
    # Преобразуем столбец 'Дата операции' в дату
    transactions['Дата операции'] = pd.to_datetime(transactions['Дата операции'], dayfirst=True)

    # Определяем дату начала интервала (три месяца назад)
    if date is None:
        today = datetime.today()
    else:
        today = pd.to_datetime(date, dayfirst=True)
    three_months_ago = today - timedelta(days=90)

    # Фильтруем транзакции по категории и сроку
    filtered_transactions = transactions[
        (transactions['Категория'] == category)
        & (transactions['Дата операции'] >= three_months_ago)
        & (transactions['Дата операции'] <= today)
    ]
    logger.info(f"Найдено {len(filtered_transactions)} транзакций по категории '{category}'.")

    # Возвращаем только интересующие нас столбцы
    columns = ['Дата операции', 'Сумма операции', 'Описание']
    return filtered_transactions[columns]

# if __name__ == "__main__":
#     # Загрузка данных из файла Excel
#     transactions = pd.read_excel('../data/operations.xlsx', engine='openpyxl')
#     # Вызов функции отчета с заданной категорией и датой
#     result = spending_by_category(transactions, category='Фастфуд', date='2020-12-01')
#     # Вывод результата
#     print(result)
