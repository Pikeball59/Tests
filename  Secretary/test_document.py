import document

def test_get_name_existing():
    """Тест поиска существующих документов"""
    assert document.get_name("10006") == "Аристарх Павлов"
    assert document.get_name("2207 876234") == "Василий Гупкин"
    assert document.get_name("11-2") == "Геннадий Покемонов"
    assert document.get_name("5455 028765") == "Василий Иванов"

def test_get_name_non_existing():
    """Тест поиска несуществующих документов"""
    assert document.get_name("101") == "Документ не найден"
    assert document.get_name("999999") == "Документ не найден"
    assert document.get_name("") == "Документ не найден"

def test_get_directory_existing():
    """Тест поиска полки для существующих документов"""
    assert document.get_directory("10006") == "2"
    assert document.get_directory("11-2") == "1"
    assert document.get_directory("2207 876234") == "1"
    assert document.get_directory("5455 028765") == "1"

def test_get_directory_non_existing():
    """Тест поиска полки для несуществующих документов"""
    assert document.get_directory("101") == "Полки с таким документом не найдено"
    assert document.get_directory("311 020204") == "Полки с таким документом не найдено"

def test_add_to_existing_shelf():
    """Тест добавления документа на существующую полку"""
    original_docs_count = len(document.documents)
    original_dirs_3_count = len(document.directories['3'])

    # Добавляет документ
    document.add('international passport', '311 020203', 'Александр Пушкин', 3)

    # Проверяем результат
    assert len(document.documents) == original_docs_count + 1
    assert document.documents[-1] == {
        "type": "international passport",
        "number": "311 020203",
        "name": "Александр Пушкин"
    }
    assert len(document.directories['3']) == original_dirs_3_count + 1
    assert '311 020203' in document.directories['3']
    assert document.get_name("311 020203") == "Александр Пушкин"
    assert document.get_directory("311 020203") == "3"

    # Восстанавливает исходное состояние
    document.documents.pop()
    document.directories['3'].remove('311 020203')

def test_add_to_new_shelf():
    """Тест добавления документа на новую полку"""
    original_docs_count = len(document.documents)
    original_dirs_count = len(document.directories)

    # Добавляет документ на новую полку
    document.add('student id', 'STU123', 'Иван Петров', 4)

    # Проверяем результат
    assert len(document.documents) == original_docs_count + 1
    assert document.documents[-1] == {
        "type": "student id",
        "number": "STU123",
        "name": "Иван Петров"
    }
    assert len(document.directories) == original_dirs_count + 1
    assert '4' in document.directories
    assert document.directories['4'] == ['STU123']
    assert document.get_name("STU123") == "Иван Петров"
    assert document.get_directory("STU123") == "4"

    # Восстанавливает исходное состояние
    document.documents.pop()
    del document.directories['4']

def test_add_duplicate_number():
    """Тест добавления документа с номером"""
    original_docs_count = len(document.documents)
    original_dirs_1_count = len(document.directories['1'])

    # Добавляет документ с существующим номером
    document.add('passport', '2207 876234', 'Другой Человек', 1)

    # Проверяет, что документ добавился
    assert len(document.documents) == original_docs_count + 1
    assert document.documents[-1]["number"] == '2207 876234'
    assert len(document.directories['1']) == original_dirs_1_count + 1
    assert document.directories['1'].count('2207 876234') == 2

    # Восстанавливает исходный код
    document.documents.pop()
    document.directories['1'].remove('2207 876234')

if __name__ == '__main__':
    # Запуск всех тестов
    test_get_name_existing()
    test_get_name_non_existing()
    test_get_directory_existing()
    test_get_directory_non_existing()
    test_add_to_existing_shelf()
    test_add_to_new_shelf()
    test_add_duplicate_number()
    print("Все тесты прошли успешно! ✅")