"""
Модуль для работы с GigaChat API через requests
"""
import requests
import uuid
import time
from typing import Optional, Dict, Any
import config
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CERT_PATH = os.path.join(BASE_DIR, 'russian_trusted_root_ca_pem.crt')

class GigaChatAPI:
    """Класс для работы с GigaChat API"""

    def __init__(self):
        self.auth_url = config.GIGACHAT_TOKEN_URL
        self.base_url = config.GIGACHAT_URL
        self.access_token = None
        self.token_expires_at = 0

    def get_token(self) -> str:
        """
        Получение access token от GigaChat API
        Returns:
            str: Access token
        """
        try:
            headers = {
                'Content-Type': 'application/x-www-form-urlencoded',
                'Accept': 'application/json',
                'RqUID': str(uuid.uuid4()),
                'Authorization': f'Bearer {config.GIGACHAT_API_KEY}'
            }

            payload = {'scope': config.GIGACHAT_SCOPE}

            response = requests.post(
                self.auth_url,
                headers=headers,
                data=payload,
                verify=CERT_PATH
            )

            response.raise_for_status()
            data = response.json()
            self.access_token = data['access_token']
            # Токен обычно действителен 30 минут
            self.token_expires_at = time.time() + 1800  # 30 минут
            print(f'[GigaChat] Токен успешно получен')
            return self.access_token

        except Exception as e:
            print(f'[GigaChat] Ошибка получения токена: {e}')
            raise

    def ensure_token(self):
        """Проверка и обновление токена при необходимости"""
        if not self.access_token or time.time() >= self.token_expires_at:
            print('[GigaChat] Токен отсутствует или истек, получаем новый...')
            self.get_token()

    def chat(self, messages: list, temperature: float = 0.7, max_tokens: int = 1024) -> Dict[str, Any]:
        """
        Отправка запроса к GigaChat
        Args:
            messages: Список сообщений в формате [{"role": "user", "content": "текст"}]
            temperature: Температура генерации (0.0 - 1.0)
            max_tokens: Максимальное количество токенов в ответе
        Returns:
            Dict с ответом от API
        """
        self.ensure_token()

        try:
            url = f'{self.base_url}'
            headers = {
                'Content-Type': 'application/json',
                'Accept': 'application/json',
                'Authorization': f'Bearer {self.access_token}'
            }

            payload = {
                'model': config.GIGACHAT_MODEL,
                'messages': messages,
                'temperature': temperature,
                'max_tokens': config.MAX_TOKENS if hasattr(config, 'MAX_TOKENS') and config.MAX_TOKENS else max_tokens
            }

            response = requests.post(
                url,
                headers=headers,
                json=payload,
                verify=CERT_PATH
            )

            response.raise_for_status()
            return response.json()

        except requests.exceptions.HTTPError as e:
            if e.response.status_code == 401:
                # Токен истек, получаем новый и повторяем запрос
                print('[GigaChat] Токен истек, обновляем...')
                self.get_token()
                return self.chat(messages, temperature, max_tokens)
            else:
                print(f'[GigaChat] Ошибка HTTP: {e}')
                raise
        except Exception as e:
            print(f'[GigaChat] Ошибка запроса: {e}')
            raise

    def get_answer(self, user_message: str, system_prompt: Optional[str] = None) -> str:
        """
        Упрощенный метод для получения ответа
        Args:
            user_message: Сообщение пользователя
            system_prompt: Системный промпт (опционально)
        Returns:
            str: Ответ от GigaChat
        """
        messages = []

        if system_prompt:
            messages.append({
                'role': 'system',
                'content': system_prompt
            })

        messages.append({
            'role': 'user',
            'content': user_message
        })

        response = self.chat(messages)
        return response['choices'][0]['message']['content']
