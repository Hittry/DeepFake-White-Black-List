"""Старт работы проверки изображений."""

from fastapi import FastAPI

from src.router import check_image_router


def create_app() -> FastAPI:
    app = FastAPI(
        title='Check Image',
        version='0.0.1',
        docs_url='/',
        redoc_url=None,
        debug=True,
    )

    # Роуты
    app.include_router(check_image_router)
    return app
