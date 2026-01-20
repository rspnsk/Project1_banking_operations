import logging

import pandas as pd

logger = logging.getLogger('servises')
file_handler = logging.FileHandler(
    'C:/Users/Юрий/PycharmProjects/Project1_banking_operations/logs/servises.log',
    mode='w', encoding='utf-8')
file_formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
file_handler.setFormatter(file_formatter)
logger.addHandler(file_handler)
logger.setLevel(logging.DEBUG)


def search_transactions(path_to_file: str, search_query: str) -> dict:
    """
    Осуществляет поиск транзакций по строке для поиска, по категориям и описаниям
    в файле транзакций. Возвращает JSON-ответ с найденными транзакциями.
    """
    # Читаем Excel-файл
    df = pd.read_excel(path_to_file, engine='openpyxl')
    logger.info(f"Открытие файла {path_to_file}.")

    # Устраняем проблему, когда в столбце попадаются не строковые значения
    df['Категория'] = df['Категория'].astype(str)
    df['Описание'] = df['Описание'].astype(str)

    # Фильтруем DataFrame.
    mask = (df['Категория'].str.contains(search_query, case=False, na=False)
            | df['Описание'].str.contains(search_query, case=False, na=False))
    # применяем маску
    filtered_df = df[mask]
    logger.info(f"Найдено {len(filtered_df)} транзакций по запросу '{search_query}'.")

    # Формируем JSON-ответ
    response = {
        "search_results": filtered_df.to_dict(orient='records')
    }
    return response


# if __name__ == "__main__":
#     path_to = "../data/operations.xlsx"
#     word_for_search = "колхоз"
#     result = search_transactions(path_to, word_for_search)
#     print(json.dumps(result, ensure_ascii=False, indent=4))
