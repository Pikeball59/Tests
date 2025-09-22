import document

def main():
    print("=== Тестирование системы документов ===")

    # Тестирую основные функции
    print("1. Владелец документа 10006:", document.get_name("10006"))
    print("2. Полка документа 11-2:", document.get_directory("11-2"))
    print("3. Поиск несуществующего документа:", document.get_name("101"))

    # Добавляю новый документ
    document.add('international passport', '311 020203', 'Александр Пушкин', 3)
    print("4. После добавления документа:")
    print("   Полка документа 311 020203:", document.get_directory("311 020203"))
    print("   Владелец документа 311 020203:", document.get_name("311 020203"))
    print("   Поиск несуществующего:", document.get_directory("311 020204"))

if __name__ == '__main__':
    main()