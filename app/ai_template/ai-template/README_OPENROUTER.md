# Инструкция по использованию OpenRouter API

## Шаг 1: Получение API-ключа
1. Перейдите на сайт https://openrouter.ai/
2. Создайте аккаунт
3. Перейдите в раздел "API Keys" в личном кабинете
4. Создайте новый API-ключ
5. Скопируйте ключ и вставьте его в файл .env

## Шаг 2: Настройка
1. Откройте файл `.env` в корне проекта
2. Замените `ваш_ключ_здесь` на полученный API-ключ
Пример:
```
OPENROUTER_API_KEY=sk-or-v1-ваш_реальный_ключ_здесь
```

## Шаг 3: Запуск
После настройки API-ключа вы можете запустить микросервис:

```bash
python enhanced_main.py --input test_grapesjs.json --output result.html --command "Add a header with navigation" --openrouter
```

## Доступные команды
- `--input`: входной JSON файл с GrapesJS структурой
- `--output`: выходной HTML файл
- `--command`: команда пользователя (например, "Add a header", "Change background to blue")
- `--openrouter`: включить обработку через OpenRouter API

## Примеры команд
- "Add a header with navigation"
- "Add a footer with copyright"
- "Change background to gradient blue"
- "Add a text component with 'Hello World' content"
- "Increase text size and change color to red"