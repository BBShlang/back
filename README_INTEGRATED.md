Интегрирован проект AI в микросервис.

Как запустить локально:
1. Перейдите в папку python_microservice
   cd python_microservice
2. Установите зависимости и запустите:
   pip install -r requirements.txt
   python app/main.py
3. Эндпоинт AI:
   POST http://localhost:8000/ai/process
   Тело JSON: {"text": "your text here"}

Docker:
  docker build -t python_microservice_ai .
  docker run -p 8000:8000 python_microservice_ai

Или через docker-compose:
  docker-compose up --build

Примечания:
- Пакет ai_template скопирован в app/ai_template/.
- Адаптер: app/integrations/ai_adapter.py
- Роутер: app/routers/ai_router.py
