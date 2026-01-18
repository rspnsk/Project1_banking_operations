from datetime import datetime
from unittest.mock import patch
import pandas as pd
import pytest
from src.utils import (get_time_for_greeting,
                   get_data_time,
                   get_path_and_period,
                   get_card_with_spend,
                   top_transactions_by_payment
                   )


# приветствие. тест для функции get_time_for_greeting
def test_morning_greeting():
    # Тест утреннего времени (час 8)
    with patch('src.utils.datetime') as mocked_datetime:
        mocked_datetime.now.return_value = datetime(2023, 12, 1, 8, 0, 0)
        greeting = get_time_for_greeting()
        assert greeting == "Доброе утро!"


def test_day_greeting():
    # Тест дневного времени (час 15)
    with patch('src.utils.datetime') as mocked_datetime:
        mocked_datetime.now.return_value = datetime(2023, 12, 1, 15, 0, 0)
        greeting = get_time_for_greeting()
        assert greeting == "Добрый день!"

def test_evening_greeting():
    # Тест вечернего времени (час 20)
    with patch('src.utils.datetime') as mocked_datetime:
        mocked_datetime.now.return_value = datetime(2023, 12, 1, 20, 0, 0)
        greeting = get_time_for_greeting()
        assert greeting == "Добрый вечер!"

def test_night_greeting():
    # Тест ночного времени (час 2)
    with patch('src.utils.datetime') as mocked_datetime:
        mocked_datetime.now.return_value = datetime(2023, 12, 1, 2, 0, 0)
        greeting = get_time_for_greeting()
        assert greeting == "Доброй ночи!"


# начало и конец периода. тест для get_data_time
# Тест с обычной датой
def test_normal_date():
    result = get_data_time("2023-12-15 12:34:56")
    expected = ["01.12.2023 12:34:56", "15.12.2023 12:34:56"]
    assert result == expected


def test_incorrect_date():
    result = get_data_time("дата")
    expected = ["Ошибка: некорректный формат даты."]
    assert result == expected


# Тест фильтрации по дате. для get_path_and_period
def test_filter_by_date(temp_excel_file):
    # Период: с 30 декабря 2021 по 31 декабря 2021
    period_date = ["30.12.2021 00:00:00", "31.12.2021 23:59:59"]
    result = get_path_and_period(temp_excel_file, period_date)
    # Проверяем, что вернулись все три транзакции
    assert len(result) == 3

# Тест обработки некорректного формата даты
def test_incorrect_date_format(temp_excel_file):
    period_date = ["некорректная дата", "еще одна некорректная дата"]
    with pytest.raises(ValueError):
        get_path_and_period(temp_excel_file, period_date)

# Тест фильтрации без попадания данных в период
def test_no_matching_data(temp_excel_file):
    # Период: январь 2022
    period_date = ["01.01.2022 00:00:00", "31.01.2022 23:59:59"]
    result = get_path_and_period(temp_excel_file, period_date)
    assert len(result) == 0


# тест общая сумма расходов по карте, для функции get_card_with_spend
@pytest.mark.parametrize("input_data,expected_output", [
    # Первый тест: одна карта с расходами
    (
        pd.DataFrame({
            "Номер карты": ["*1234"],
            "Сумма операции": [-1000.00]
        }),
        [{
            "last_digits": "1234",
            "total_spent": 1000.00,
            "cashback": 10.00
        }]
    ),
    # Второй тест: две карты с разными расходами
    (
        pd.DataFrame({
            "Номер карты": ["*5678", "*9012"],
            "Сумма операции": [-2000.00, -500.00]
        }),
        [
            {
                "last_digits": "5678",
                "total_spent": 2000.00,
                "cashback": 20.00
            },
            {
                "last_digits": "9012",
                "total_spent": 500.00,
                "cashback": 5.00
            }
        ]
    ),
    # Третий тест: смешанные операции (расходы и пополнения)
    (
        pd.DataFrame({
            "Номер карты": ["*1111", "*2222", "*3333"],
            "Сумма операции": [-1000.00, 500.00, -300.00]
        }),
        [
            {
                "last_digits": "1111",
                "total_spent": 1000.00,
                "cashback": 10.00
            },
            {
                "last_digits": "3333",
                "total_spent": 300.00,
                "cashback": 3.00
            }
        ]
    )
])
def test_get_card_with_spend(input_data, expected_output):
    result = get_card_with_spend(input_data)
    assert result == expected_output


# тесты для топ-5 транзакций
@pytest.mark.parametrize("input_data,expected_output", [
    # Тест 1: Три транзакции
    (
        pd.DataFrame({
            "Дата операции": ["01.12.2023", "02.12.2023", "03.12.2023"],
            "Сумма платежа": [-1000.00, -500.00, -2000.00],
            "Категория": ["Супермаркет", "Фастфуд", "Каршеринг"],
            "Описание": ["Покупка еды", "McDonald's", "Ситидрайв"]
        }),
        [
            {
                "date": "03.12.2023",
                "amount": -2000.00,
                "category": "Каршеринг",
                "description": "Ситидрайв"
            },
            {
                "date": "01.12.2023",
                "amount": -1000.00,
                "category": "Супермаркет",
                "description": "Покупка еды"
            },
            {
                "date": "02.12.2023",
                "amount": -500.00,
                "category": "Фастфуд",
                "description": "McDonald's"
            }
        ]
    ),
    # # Тест 2: Несколько транзакций с положительными и отрицательными платежами
    (
        pd.DataFrame({
            "Дата операции": ["01.12.2023", "02.12.2023", "03.12.2023", "04.12.2023"],
            "Сумма платежа": [-1000.00, -500.00, -2000.00, 300.00],
            "Категория": ["Супермаркет", "Фастфуд", "Каршеринг", "Пополнение"],
            "Описание": ["Покупка еды", "McDonald's", "Ситидрайв", "Пополнение счета"]
        }),
        [
            {
                "date": "03.12.2023",
                "amount": -2000.00,
                "category": "Каршеринг",
                "description": "Ситидрайв"
            },
            {
                "date": "01.12.2023",
                "amount": -1000.00,
                "category": "Супермаркет",
                "description": "Покупка еды"
            },
            {
                "date": "02.12.2023",
                "amount": -500.00,
                "category": "Фастфуд",
                "description": "McDonald's"
            },
            {
                "date": "04.12.2023",
                "amount": 300.00,
                "category": "Пополнение",
                "description": "Пополнение счета"
            }
        ]
    ),
])
def test_top_transactions_by_payment(input_data, expected_output):
    result = top_transactions_by_payment(input_data)
    assert result == expected_output