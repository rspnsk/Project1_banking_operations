import logging
from datetime import datetime

import pandas as pd
from pandas import DataFrame

# Создание и получение именованного логера
logger = logging.getLogger('utilsutils')
# Создаем хендлер для вывода в файл
file_handler = logging.FileHandler(
    'C:/Users/Юрий/PycharmProjects/Project1_banking_operations/logs/utils.log',
    mode='w', encoding='utf-8')
# Создаем форматер для форматирования вывода используемого хендлера.
file_formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
# устанавливаем созданный форматер для хендлера
file_handler.setFormatter(file_formatter)
# добавляем хендлер в логер
logger.addHandler(file_handler)
# Устанавливаем уровень логирования
logger.setLevel(logging.DEBUG)


def get_time_for_greeting():
    """
    Функция возвращает «Доброе утро» / «Добрый день» /
    «Добрый вечер» / «Доброй ночи» в зависимости от текущего времени.
    """
    user_datetime_hour = datetime.now().hour
    if 5 <= user_datetime_hour < 12:
        return "Доброе утро!"
    elif 12 < user_datetime_hour < 18:
        return "Добрый день!"
    elif 18 < user_datetime_hour < 22:
        return "Добрый вечер!"
    else:
        return "Доброй ночи!"


def get_data_time(date_time: str, date_format: str = "%Y-%m-%d %H:%M:%S") -> list[str]:
    """
    Функция преобразует входящую строку с датой и временем в список из двух строк,
    содержащих начало месяца и исходную дату в заданном формате.
    """
    try:
        # Преобразуем строку в объект datetime
        dt = datetime.strptime(date_time, date_format)
        start_of_month = dt.replace(day=1)

        return [
            start_of_month.strftime("%d.%m.%Y %H:%M:%S"),
            dt.strftime("%d.%m.%Y %H:%M:%S")
        ]
    except ValueError:
        # Если формат даты неверный, возвращаем сообщение об ошибке
        return ["Ошибка: некорректный формат даты."]


def get_path_and_period(path_fo_file: str, period_date: list) -> DataFrame:
    """
    Функция принимает путь к Excel-файлу и массив с двумя датами (началом и концом периода),
    фильтрует таблицу по этим датам и возвращает отфильтрованный DataFrame
    """
    df = pd.read_excel(path_fo_file, sheet_name="Отчет по операциям")

    df["Дата операции"] = pd.to_datetime(df["Дата операции"], dayfirst=True)

    try:
        # Преобразуем даты в нужный формат с проверкой корректности
        start_date = datetime.strptime(period_date[0], "%d.%m.%Y %H:%M:%S")
        end_date = datetime.strptime(period_date[1], "%d.%m.%Y %H:%M:%S")
    except ValueError:
        raise ValueError("Некорректный формат даты.")

    # Фильтруем данные по периоду
    filtered_df = df[
        (df["Дата операции"] >= start_date)
        & (df["Дата операции"] <= end_date)
    ]

    return filtered_df


def get_card_with_spend(filtered_df: pd.DataFrame) -> list[dict]:
    """
    Возвращает JSON с информацией по каждой карте.
    """
    expenses_df = filtered_df[filtered_df["Сумма операции"] < 0]
    grouped = expenses_df.groupby(['Номер карты'])['Сумма операции'].sum().reset_index()
    grouped['Кэшбэк'] = -(grouped['Сумма операции'] // 100)

    card_spend_transactions = []
    for _, row in grouped.iterrows():
        card_info = {
            "last_digits": str(row['Номер карты'])[-4:],  # последние 4 цифры
            "total_spent": abs(round(row['Сумма операции'], 2)),
            "cashback": round(row['Кэшбэк'], 2)
        }
        card_spend_transactions.append(card_info)

    return card_spend_transactions


def top_transactions_by_payment(filtered_df: DataFrame) -> list[dict]:
    """
    Функция принимает DataFrame и возвращает топ-5 транзакций
    по абсолютной величине суммы платежа, без учёта знака.
    """
    important_columns = ["Дата операции", "Сумма платежа", "Категория", "Описание"]
    top_transactions = filtered_df[important_columns].copy()
    top_transactions["Abs_Sum"] = abs(top_transactions["Сумма платежа"])
    # Сортируем *до* head(5), чтобы точно получить топ-5
    top_transactions = top_transactions.sort_values(by="Abs_Sum", ascending=False)
    top_transactions = top_transactions.head(5)
    top_transactions["Дата операции"] = pd.to_datetime(top_transactions["Дата операции"], dayfirst=True)
    response = [
        {
            "date": row["Дата операции"].strftime('%d.%m.%Y'),
            "amount": round(row["Сумма платежа"], 2),
            "category": row["Категория"],
            "description": row["Описание"]
        }
        for _, row in top_transactions.iterrows()
    ]
    logger.info(f"Сформировали ответ с {len(response)} транзакциями.")
    return response
