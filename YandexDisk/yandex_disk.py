import requests

class YandexDisk:
    def __init__(self, token):
        self.token = token
        self.base_url = "https://cloud-api.yandex.net/v1/disk/resources"
        self.headers = {
            'Authorization': f'OAuth {token}',
            'Content-Type': 'application/json'
        }

    def create_folder(self, folder_path):
        """Создаю папку на Яндекс.Диске"""
        params = {'path': folder_path}
        response = requests.put(self.base_url, headers=self.headers, params=params)
        return response

    def check_folder_exists(self, folder_path):
        """Проверяю существование папки"""
        params = {'path': folder_path}
        response = requests.get(self.base_url, headers=self.headers, params=params)
        return response.status_code == 200