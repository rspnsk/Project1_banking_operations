from unittest.mock import MagicMock, patch

import pytest

from src.utils_api import get_currency_rates, get_stock_prices


# Тест успешной работы функции
@patch("requests.get")
def test_correct_exchange(mock_get):
    mock_get.return_value.json.return_value = {"rates": {"RUB": 100}}  # Подготавливаем фиктивный ответ
    result = get_currency_rates("USD")
    assert result == 100  # Проверяем, что функция вернула корректный курс
    mock_get.assert_called_once()  # Проверяем, что был сделан один запрос


# Тест обработки ошибки (несуществующего ключа)
@patch("requests.get")
def test_error_exchange(mock_get):
    mock_get.return_value.json.return_value = {}  # Фиктивный ответ без ключей
    with pytest.raises(KeyError):  # Ждем, что функция выбросит исключение KeyError
        get_currency_rates("USD")
    mock_get.assert_called_once()  # Проверяем, что был сделан один запрос


# Тест успешного получения цены акции
@patch("yfinance.Ticker")
def test_get_stock_prices_success(mock_ticker):
    # Эмулируем объект Ticker и его методы
    mock_history = MagicMock()
    mock_history.history.return_value = None  # История котировок игнорируется
    mock_ticker.return_value = MagicMock(info={"regularMarketPrice": 150.12}, history=mock_history)

    # Вызываем функцию
    result = get_stock_prices("AAPL")

    # Проверяем результат
    assert result == 150.12
    mock_ticker.assert_called_once_with("AAPL")


# Тест обработки ошибки
@patch("yfinance.Ticker")
def test_get_stock_prices_error(mock_ticker):
    # Эмулируем ошибку при получении данных
    mock_ticker.side_effect = Exception("Акция не найдена")

    # Вызываем функцию
    result = get_stock_prices("INVALID_STOCK")

    # Проверяем, что функция вернула None
    assert result is None
    mock_ticker.assert_called_once_with("INVALID_STOCK")
