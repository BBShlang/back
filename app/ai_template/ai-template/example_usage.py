# Пример расширенного использования OpenRouter клиента
from openrouter_client import OpenRouterClient
import os

def main():
    # Создаем клиент
    client = OpenRouterClient()
    
    # Пример использования различных моделей
    models_examples = [
        {
            "model": "openai/gpt-3.5-turbo",
            "prompt": "Объясни, что такое машинное обучение простыми словами"
        },
        {
            "model": "google/gemini-pro",
            "prompt": "Перечисли 5 преимуществ использования Python для разработки"
        }
    ]
    
    for example in models_examples:
        print(f"\nИспользуем модель: {example['model']}")
        print("-" * 50)
        
        messages = [
            {"role": "user", "content": example["prompt"]}
        ]
        
        try:
            response = client.chat_completion(
                model=example["model"],
                messages=messages,
                temperature=0.7,
                max_tokens=500
            )
            
            print(response['choices'][0]['message']['content'])
            
        except Exception as e:
            print(f"Ошибка при работе с моделью {example['model']}: {e}")

if __name__ == "__main__":
    main()