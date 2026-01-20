from src.reports import spending_by_category


# Тест фильтрации по категории и дате
def test_spending_by_category_with_date(sample_transactions):
    result = spending_by_category(sample_transactions, "Супермаркет", "2023-12-03")
    # Проверяем количество транзакций по заданной категории и дате
    assert len(result) == 2


# Тест отсутствия данных по категории
def test_spending_by_category_no_data(sample_transactions):
    result = spending_by_category(sample_transactions, "Автомобили", "2023-12-03")
    # Проверяем, что результат пустой
    assert len(result) == 0
