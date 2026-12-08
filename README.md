# Alisa & GigaChat API

Lightweight Python wrappers for two Russian LLM services: **YandexGPT (Alisa)** and **GigaChat (Sber)**. Built on `requests`, no heavy SDKs.

Лёгкие Python-обёртки для двух российских LLM-сервисов: **YandexGPT (Алиса)** и **GigaChat (Сбер)**. На базе `requests`, без тяжёлых SDK.

---

## English

### Features
- **YandexGPT** — chat completions via Yandex Cloud Foundation Models.
- **GigaChat** — chat completions via Sber GigaChat with automatic OAuth token refresh (30 min TTL) and Russian Trusted Root CA verification.
- Simple `get_answer(message, system_prompt)` helpers and a lower-level `chat(messages, temperature, max_tokens)` method.

### Project structure
| File | Description |
|------|-------------|
| [`alisa_api.py`](alisa_api.py) | `AlisaAPI` — YandexGPT client |
| [`gigachat_api.py`](gigachat_api.py) | `GigaChatAPI` — GigaChat client |
| [`config.py`](config.py) | API keys, URLs, model names |
| `russian_trusted_root_ca_pem.crt` | Root CA required for GigaChat TLS |

### Installation
```bash
pip install -r requirements.txt
```

### Configuration
Edit [`config.py`](config.py) and fill in your credentials:
```python
GIGACHAT_API_KEY = 'your_gigachat_api_key'
YANDEXGPT_API_KEY = 'your_yandex_api_key'
YANDEXGPT_FOLDER_ID = 'your_folder_id'
```

### Usage
```python
from gigachat_api import GigaChatAPI
from alisa_api import AlisaAPI

# GigaChat
giga = GigaChatAPI()
print(giga.get_answer('Hello!', system_prompt='You are a helpful assistant.'))

# YandexGPT
alisa = AlisaAPI()
print(alisa.get_answer('Hello!', system_prompt='You are a helpful assistant.'))
```

---

## Русский

### Возможности
- **YandexGPT** — генерация ответов через Foundation Models Yandex Cloud.
- **GigaChat** — генерация ответов через GigaChat Сбера с автоматическим обновлением OAuth-токена (срок 30 мин) и проверкой через Russian Trusted Root CA.
- Удобные методы `get_answer(message, system_prompt)` и низкоуровневые `chat(messages, temperature, max_tokens)`.

### Структура проекта
| Файл | Описание |
|------|----------|
| [`alisa_api.py`](alisa_api.py) | `AlisaAPI` — клиент YandexGPT |
| [`gigachat_api.py`](gigachat_api.py) | `GigaChatAPI` — клиент GigaChat |
| [`config.py`](config.py) | Ключи API, URL, названия моделей |
| `russian_trusted_root_ca_pem.crt` | Корневой сертификат для TLS GigaChat |

### Установка
```bash
pip install -r requirements.txt
```

### Настройка
Отредактируйте [`config.py`](config.py) и укажите свои данные:
```python
GIGACHAT_API_KEY = 'your_gigachat_api_key'
YANDEXGPT_API_KEY = 'your_yandex_api_key'
YANDEXGPT_FOLDER_ID = 'your_folder_id'
```

### Использование
```python
from gigachat_api import GigaChatAPI
from alisa_api import AlisaAPI

# GigaChat
giga = GigaChatAPI()
print(giga.get_answer('Привет!', system_prompt='Ты полезный ассистент.'))

# YandexGPT
alisa = AlisaAPI()
print(alisa.get_answer('Привет!', system_prompt='Ты полезный ассистент.'))
```

---

## Requirements / Зависимости
- Python 3.8+
- `requests>=2.34.0`
