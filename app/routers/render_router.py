from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import Any, Dict
import json
import html as html_lib


router = APIRouter(tags=["render"])


class RenderRequest(BaseModel):
    """
    То, что шлёт Java-бэкенд через PythonRenderService:

    body: { "json_data": "<строка JSON>" }  или  { "json_data": { ...объект... } }
    """
    json_data: Any


@router.post("/render")
async def render_page(req: RenderRequest) -> Dict[str, str]:
    """
    Простой, но надёжный рендер:

    - принимает GrapesJS-модель (строкой или объектом),
    - пытается распарсить строку как JSON,
    - заворачивает результат в минимальный HTML,
    - всегда возвращает { "html": "...", "css": "" }.

    Это полностью удовлетворяет текущий Java-бэкенд:
    - PythonRenderService ждёт хотя бы поле "html" в ответе.
    """
    # 1. Приводим вход к питоновскому объекту
    try:
        data = req.json_data
        if isinstance(data, str):
            try:
                parsed = json.loads(data)
            except json.JSONDecodeError:
                # это может быть сразу HTML или что-то ещё — просто используем как есть
                parsed = data
        else:
            parsed = data

    except Exception as e:
        raise HTTPException(status_code=400, detail=f"invalid_json_data: {e}")

    # 2. Делаем человеческий текст для <pre>
    if isinstance(parsed, (dict, list)):
        pretty = json.dumps(parsed, ensure_ascii=False, indent=2)
    else:
        pretty = str(parsed)

    escaped = html_lib.escape(pretty)

    html = f"""<!DOCTYPE html>
<html lang="ru">
<head>
  <meta charset="UTF-8">
  <title>Landing preview</title>
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <style>
    body {{
      margin: 0;
      font-family: system-ui, -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
      background: #f5f5f5;
      padding: 24px;
    }}
    .card {{
      max-width: 960px;
      margin: 0 auto;
      background: #ffffff;
      border-radius: 16px;
      box-shadow: 0 12px 40px rgba(15, 23, 42, 0.18);
      padding: 24px;
      box-sizing: border-box;
      overflow-x: auto;
    }}
    pre {{
      white-space: pre-wrap;
      font-size: 14px;
      line-height: 1.5;
    }}
    h1 {{
      font-size: 20px;
      margin-bottom: 16px;
    }}
  </style>
</head>
<body>
  <div class="card">
    <h1>Пока что это превью JSON-модели</h1>
    <pre>{escaped}</pre>
  </div>
</body>
</html>"""

    # Java ждёт хотя бы html; css можно оставить пустым на будущее
    return {"html": html, "css": ""}
