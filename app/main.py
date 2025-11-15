from fastapi import FastAPI
import uvicorn
import os

app = FastAPI(title="Python Microservice with AI Integration")

# Подключаем существующие маршруты, если есть
try:
    # импортируем все роутеры из app.routers.* автоматически
    from importlib import import_module
    import pkgutil
    import app.routers as _routers_pkg

    package_path = _routers_pkg.__path__
    for finder, name, ispkg in pkgutil.iter_modules(package_path):
        mod = import_module(f"app.routers.{name}")
        if hasattr(mod, 'router'):
            app.include_router(mod.router)
except Exception:
    # если пакет routers отсутствует или импорт невозможен — игнорируем
    pass

# тестовый корневой эндпоинт
@app.get("/")
async def root():
    return {"status": "ok", "service": "python_microservice_with_ai"}

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 4000))
    uvicorn.run(app, host='0.0.0.0', port=port)
