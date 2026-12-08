"""
Модуль для работы с YandexGPT (Алиса) API через requests
"""
import requests
from typing import Optional, Dict, Any
import config


class AlisaAPI:
    """Класс для работы с YandexGPT API"""

    def __init__(self):
        self.url = config.YANDEXGPT_URL
        self.api_key = config.YANDEXGPT_API_KEY
        self.folder_id = config.YANDEXGPT_FOLDER_ID
        # modelUri имеет формат: gpt://<folder_id>/<model>/<version>
        self.model_uri = f'gpt://{self.folder_id}/{config.YANDEXGPT_MODEL}/latest'

    def chat(self, messages: list, temperature: float = 0.7, max_tokens: int = 1024) -> Dict[str, Any]:
        """
        Отправка запроса к YandexGPT
        Args:
            messages: Список сообщений в формате [{"role": "user", "text": "текст"}]
            temperature: Температура генерации (0.0 - 1.0)
            max_tokens: Максимальное количество токенов в ответе
        Returns:
            Dict с ответом от API
        """
        try:
            headers = {
                'Content-Type': 'application/json',
                'Accept': 'application/json',
                'Authorization': f'Api-Key {self.api_key}',
                'x-folder-id': self.folder_id,
            }

            payload = {
                'modelUri': self.model_uri,
                'completionOptions': {
                    'stream': False,
                    'temperature': temperature,
                    'maxTokens': str(config.MAX_TOKENS if hasattr(config, 'MAX_TOKENS') and config.MAX_TOKENS else max_tokens),
                },
                'messages': messages,
            }

            response = requests.post(self.url, headers=headers, json=payload)
            response.raise_for_status()
            return response.json()

        except Exception as e:
            print(f'[Alisa] Ошибка запроса: {e}')
            raise

    def get_answer(self, user_message: str, system_prompt: Optional[str] = None) -> str:
        """
        Упрощенный метод для получения ответа
        Args:
            user_message: Сообщение пользователя
            system_prompt: Системный промпт (опционально)
        Returns:
            str: Ответ от YandexGPT
        """
        messages = []

        if system_prompt:
            messages.append({'role': 'system', 'text': system_prompt})

        messages.append({'role': 'user', 'text': user_message})

        response = self.chat(messages)
        return response['alternatives'][0]['message']['text']
