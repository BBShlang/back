import os
import requests
from typing import Dict, Optional

# Загружаем переменные окружения из файла .env, если он существует
try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass  # Если python-dotenv не установлен, продолжаем без него

class OpenRouterClient:
    """
    Базовый клиент для работы с OpenRouter API
    """

    def __init__(self, api_key: Optional[str] = None):
        """
        Инициализация клиента OpenRouter

        Args:
            api_key: API ключ для аутентификации.
                    Если не указан, будет использоваться переменная окружения OPENROUTER_API_KEY
        """
        self.api_key = api_key or os.getenv('OPENROUTER_API_KEY')
        if not self.api_key:
            raise ValueError("API ключ не найден. Укажите его через параметр api_key или переменную окружения OPENROUTER_API_KEY")

        self.base_url = "https://openrouter.ai/api/v1"
        self.headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }

    def chat_completion(self,
                       model: str,
                       messages: list,
                       temperature: float = 0.7,
                       max_tokens: Optional[int] = None) -> Dict:
        """
        Отправка запроса на генерацию чат-ответа

        Args:
            model: Название модели (например, 'openai/gpt-3.5-turbo', 'openai/gpt-4')
            messages: Список сообщений в формате [{"role": "user", "content": "текст"}]
            temperature: Температура генерации (0.0 - 2.0)
            max_tokens: Максимальное количество токенов в ответе

        Returns:
            Словарь с ответом API
        """
        url = f"{self.base_url}/chat/completions"

        payload = {
            "model": model,
            "messages": messages,
            "temperature": temperature
        }

        if max_tokens:
            payload["max_tokens"] = max_tokens

        response = requests.post(url, headers=self.headers, json=payload)

        if response.status_code == 200:
            return response.json()
        else:
            raise Exception(f"Ошибка API: {response.status_code} - {response.text}")


# Пример использования
if __name__ == "__main__":
    # Получаем API ключ из переменной окружения
    client = OpenRouterClient()

    # Пример сообщения
    messages = [
        {"role": "user", "content": "Привет, расскажи кратко о себе"}
    ]

    try:
        response = client.chat_completion(
            model="openai/gpt-3.5-turbo",
            messages=messages,
            temperature=0.7
        )
        print("Ответ от модели:")
        print(response['choices'][0]['message']['content'])
    except Exception as e:
        print(f"Произошла ошибка: {e}")