import unittest
from unittest.mock import Mock, patch
from yandex_disk import YandexDisk

class TestYandexDisk(unittest.TestCase):

    def setUp(self):
        """Подготовка перед каждым тестом"""
        self.token = "Тут должен быть Ваш токен"
        self.yd = YandexDisk(self.token)
        self.test_folder = "/test_folder_api"

    @patch('yandex_disk.requests.put')
    @patch('yandex_disk.requests.get')
    def test_create_folder_success(self, mock_get, mock_put):
        """Создаю положительный тест: то есть, создание папки и проверка её наличия"""
        # Настраиваю моки (код 200)
        mock_response_put = Mock()
        mock_response_put.status_code = 200
        mock_put.return_value = mock_response_put

        mock_response_get = Mock()
        mock_response_get.status_code = 200
        mock_get.return_value = mock_response_get

        # Создаю папку
        response = self.yd.create_folder(self.test_folder)

        # Проверяю код ответа
        self.assertEqual(response.status_code, 200, "Код ответа должен быть 200")

        # Проверяю, что папка появилась в списке файлов
        folder_exists = self.yd.check_folder_exists(self.test_folder)
        self.assertTrue(folder_exists, "Папка должна существовать после создания")

    @patch('yandex_disk.requests.put')
    def test_create_folder_already_exists(self, mock_put):
        """Создаю отрицательный тест: создание уже существующей папки"""
        mock_response = Mock()
        mock_response.status_code = 409
        mock_put.return_value = mock_response

        response = self.yd.create_folder(self.test_folder)
        self.assertEqual(response.status_code, 409)

    @patch('yandex_disk.requests.put')
    def test_create_folder_unauthorized(self, mock_put):
        """Создаю отрицательный тест: неверный токен"""
        mock_response = Mock()
        mock_response.status_code = 401
        mock_put.return_value = mock_response

        yd_unauthorized = YandexDisk("invalid_token_123")
        response = yd_unauthorized.create_folder(self.test_folder)
        self.assertEqual(response.status_code, 401)

if __name__ == '__main__':
    unittest.main()