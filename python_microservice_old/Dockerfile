FROM python:3.12-slim

WORKDIR /app

# Если у тебя уже есть requirements.txt – используем его
# Иначе можно создать рядом простой requirements.txt:
# fastapi
# uvicorn[standard]
# pydantic
COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY app ./app

ENV PORT=4000

EXPOSE 4000

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "4000"]
