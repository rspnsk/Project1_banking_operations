from unittest.mock import patch
import pytest
import responses
from src.utils_api import get_currency_rates, get_stock_prices
import requests



@pytest.fixture
def mock_user_settings():
    """Фикстура для мокирования настроек пользователя."""
    with patch("src.utils_api.get_user_settings") as mock:
        mock.return_value = {'user_currencies': ['USD', 'EUR']}
        yield mock

@patch("src.utils_api.requests.get")
def test_get_currency_rates_success(mock_get, mock_user_settings):
    """Тест успешного получения курсов валют."""
    # Мокируем ответ API
    mock_get.return_value.json.return_value = {
        "rates": {"USD": 0.01, "EUR": 0.009}
    }

    # Вызов тестируемой функции
    rates = get_currency_rates(base_currency='RUB')

    # Проверки
    assert len(rates) == 2
    assert rates[0]['currency'] == 'USD'
    assert rates[0]['rate'] == 100.0
    assert rates[1]['currency'] == 'EUR'
    assert rates[1]['rate'] == pytest.approx(111.11, 0.01) # Используем pytest.approx для сравнения чисел с плавающей точкой
    mock_get.assert_called_once()


@patch("src.utils_api.requests.get")
def test_get_currency_rates_api_error(mock_get, mock_user_settings):
    """Тест обработки ошибок API."""
    # Мокируем ситуацию, когда API возвращает ошибку
    mock_get.side_effect = requests.exceptions.RequestException("API Error")

    # Проверяем, что функция вызывает исключение
    with pytest.raises(requests.exceptions.RequestException):
        get_currency_rates(base_currency='RUB')
    mock_get.assert_called_once()


# # Фиктивные настройки пользователя
# user_settings_mock = {'user_currencies': ['USD', 'EUR']}
#
# # Фиктивный токен API
# api_key_layer = 'fake_api_key'




