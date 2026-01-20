from src.services import search_transactions


# Тест поиска по категории
def test_search_by_category(temp_excel_file_2):
    result = search_transactions(temp_excel_file_2, "Супермаркет")
    expected = {
        "search_results": [
            {
                "Дата операции": "2023-12-01",
                "Сумма операции": -1000.00,
                "Категория": "Супермаркет",
                "Описание": "Покупка еды"
            }
        ]
    }
    assert result == expected


# Тест поиска по описанию
def test_search_by_description(temp_excel_file_2):
    result = search_transactions(temp_excel_file_2, "McDonald's")
    expected = {
        "search_results": [
            {
                "Дата операции": "2023-12-02",
                "Сумма операции": -500.00,
                "Категория": "Фастфуд",
                "Описание": "McDonald's"
            }
        ]
    }
    assert result == expected


# Тест отсутствия совпадений
def test_no_matches(temp_excel_file_2):
    result = search_transactions(temp_excel_file_2, "Машинка")
    expected = {
        "search_results": []
    }
    assert result == expected
