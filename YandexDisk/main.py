from yandex_disk import YandexDisk

def main():
    YA_TOKEN = "Тут должен быть Ваш токен"

    yd = YandexDisk(YA_TOKEN)
    test_folder = "Новая папка по дз"

    print("=== Тестирование Яндекс.Диск API ===")

    # Проверяю, существует ли папка
    print(f"1. Проверка существования папки: {yd.check_folder_exists(test_folder)}")

    # Создаю папку
    print(f"2. Создаем папку '{test_folder}'")
    response = yd.create_folder(test_folder)
    print(f"   Код ответа: {response.status_code}")

    # Проверяю результат
    if response.status_code == 200:
        print("✅ Папка успешно создана")

        # Проверяю, что папка появилась в списке файлов
        if yd.check_folder_exists(test_folder):
            print("✅ Папка найдена в списке файлов")
        else:
            print("❌ Папка не найдена в списке файлов")

    elif response.status_code == 201:
        print("✅ Папка создана (код 201)")
        if yd.check_folder_exists(test_folder):
            print("✅ Папка найдена в списке файлов")
        else:
            print("❌ Папка не найдена в списке файлов")

    elif response.status_code == 409:
        print("ℹ️  Папка уже существует")
        # Проверяю, что папка действительно существует
        if yd.check_folder_exists(test_folder):
            print("✅ Папка подтверждена в списке файлов")
        else:
            print("❌ Папка не найдена, несмотря на ошибку 409")

    elif response.status_code == 401:
        print("❌ Ошибка авторизации. Проверьте токен")

    elif response.status_code == 400:
        print("❌ Неверный запрос")

    else:
        print(f"❌ Неизвестная ошибка: {response.status_code}")
        print(f"Текст ошибки: {response.text}")

    print("\n=== Тест завершен ===")


if __name__ == '__main__':
    main()