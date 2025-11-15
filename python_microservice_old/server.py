from fastapi import FastAPI, File, UploadFile
from jinja2 import Environment
import json
from typing import Dict, Any

app = FastAPI()

@app.post("/json-to-html")
async def json_to_html(data: Dict[Any, Any]):
    """
    Принимает JSON с ключами 'html' и 'css', возвращает сгенерированный HTML
    """
    # Проверяем, что JSON содержит необходимые ключи
    if "html" in data and "css" in data:
        html = data["html"]
        css = data["css"]

        # Генерация финального HTML
        template_str = """<!DOCTYPE html>
<html lang="ru">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Лендинг</title>
  <style>{{ css|safe }}</style>
</head>
<body>{{ html|safe }}</body>
</html>"""

        env = Environment()
        template = env.from_string(template_str)
        html_output = template.render(css=css, html=html)

        return {"html": html_output}
    else:
        return {"error": "Expected JSON with 'html' and 'css' keys"}

@app.post("/upload-stub-json")
async def upload_stub_json(file: UploadFile = File(...)):
    """
    Загружает JSON-файл и возвращает сгенерированный HTML
    """
    contents = await file.read()
    data = json.loads(contents)

    if "html" in data and "css" in data:
        html = data["html"]
        css = data["css"]

        # Генерация финального HTML
        template_str = """<!DOCTYPE html>
<html lang="ru">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Лендинг</title>
  <style>{{ css|safe }}</style>
</head>
<body>{{ html|safe }}</body>
</html>"""

        env = Environment()
        template = env.from_string(template_str)
        html_output = template.render(css=css, html=html)

        return {"html": html_output}
    else:
        return {"error": "Expected JSON with 'html' and 'css' keys"}