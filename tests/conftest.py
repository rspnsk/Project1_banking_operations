import pandas as pd
import pytest


# Фикстура для временного файла Excel с данными
@pytest.fixture(scope="session")
def temp_excel_file(tmpdir_factory):
    df = pd.DataFrame({
        "Дата операции": ["31.12.2021 16:44:00", "31.12.2021 16:42:04", "30.12.2021 22:22:03"],
        "Сумма операции": [-160.89, -64.00, -20000.00]
    })
    df["Дата операции"] = pd.to_datetime(df["Дата операции"], dayfirst=True)
    tmp_path = tmpdir_factory.mktemp("data").join("operations.xlsx")
    df.to_excel(tmp_path, sheet_name="Отчет по операциям", index=False)
    yield str(tmp_path)


# Фикстура для временного файла Excel с данными
@pytest.fixture(scope="session")
def temp_excel_file_2(tmpdir_factory):
    df = pd.DataFrame({
        "Дата операции": ["2023-12-01", "2023-12-02", "2023-12-03"],
        "Сумма операции": [-1000.00, -500.00, -2000.00],
        "Категория": ["Супермаркет", "Фастфуд", "Каршеринг"],
        "Описание": ["Покупка еды", "McDonald's", "Ситидрайв"]
    })
    tmp_path = tmpdir_factory.mktemp("data").join("operations.xlsx")
    df.to_excel(tmp_path, sheet_name="Отчет по операциям", index=False)
    yield str(tmp_path)


# Фикстура для временного датафрейма с транзакциями
@pytest.fixture
def sample_transactions():
    return pd.DataFrame({
        "Дата операции": ["2023-12-01", "2023-12-02", "2023-12-03", "2023-11-01", "2023-10-01"],
        "Сумма операции": [-1000.00, -500.00, -2000.00, -300.00, -400.00],
        "Категория": ["Супермаркет", "Фастфуд", "Каршеринг", "Супермаркет", "Фастфуд"],
        "Описание": ["Покупка еды", "Закуска", "Ситидрайв", "Овощи", "Салат"]
    })
