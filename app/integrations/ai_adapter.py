from typing import Any, Dict


class AIAdapter:
    """
    Лёгкий адаптер для эндпоинта /ai/process.

    Сейчас он НЕ использует тяжёлый модуль ai_template.
    Он просто строит минимальную GrapesJS-модель лендинга по текстовому промпту.

    Формат результата подобран под Java-бэкенд:
    - /ai/process возвращает { "data": { "model": ... } }
    - Java (AiService) вытаскивает data.model и отдаёт его фронту.
    """

    def __init__(self) -> None:
        # Никакой тяжёлой инициализации здесь не делаем
        self._initialized = True

    def process(self, text: str) -> Dict[str, Any]:
        """
        Унифицированный метод.

        Возвращает словарь:
        {
          "success": True/False,
          "result": <объект> или "error": <строка>
        }
        """
        try:
            # Минимальная GrapesJS-модель, совместимая с твоим редактором
            model: Dict[str, Any] = {
                "pages": [
                    {
                        "id": "page-1",
                        "name": "AI Generated Page",
                        "frames": [
                            {
                                "id": "frame-1",
                                "component": {
                                    "type": "wrapper",
                                    "tagName": "div",
                                    "attributes": {
                                        "class": "ai-landing-wrapper"
                                    },
                                    "components": [
                                        {
                                            "type": "text",
                                            "tagName": "h1",
                                            "content": "AI Landing"
                                        },
                                        {
                                            "type": "text",
                                            "tagName": "p",
                                            "content": f"Описание от нейросети (черновик): {text}"
                                        },
                                        {
                                            "type": "text",
                                            "tagName": "button",
                                            "content": "Связаться",
                                            "attributes": {
                                                "class": "cta-button"
                                            }
                                        }
                                    ]
                                }
                            }
                        ]
                    }
                ],
                "assets": [],
                "styles": [
                    {
                        "selectors": ["body"],
                        "style": {
                            "margin": "0",
                            "font-family": "system-ui, -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif"
                        }
                    },
                    {
                        "selectors": [".ai-landing-wrapper"],
                        "style": {
                            "min-height": "100vh",
                            "display": "flex",
                            "flex-direction": "column",
                            "justify-content": "center",
                            "align-items": "center",
                            "padding": "40px",
                            "background": "linear-gradient(135deg, #f0f4ff, #fff0f8)"
                        }
                    },
                    {
                        "selectors": [".cta-button"],
                        "style": {
                            "padding": "12px 24px",
                            "border-radius": "999px",
                            "border": "none",
                            "cursor": "pointer"
                        }
                    }
                ]
            }

            # ВАЖНО: result содержит ключ "model",
            # чтобы Java смогла вернуть его фронту как { model: ... }
            return {
                "success": True,
                "result": {
                    "model": model
                }
            }

        except Exception as e:
            return {
                "success": False,
                "error": str(e)
            }
