"""Модель проверки изображений."""

from pydantic import BaseModel, Field


class CheckImageModel(BaseModel):
    """Проверка изображения."""

    is_exist_in_white_list: bool = Field(
        description="Изображение найдено в белом списке.",
        examples=[True],
    )

    is_exist_in_black_list: bool = Field(
        description="Изображение найдено в черном списке.",
        examples=[True],
    )
