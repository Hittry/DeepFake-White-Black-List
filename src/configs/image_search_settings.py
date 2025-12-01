"""Конфигурация для поиска изображений."""

from functools import cache

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict

from dotenv import load_dotenv
load_dotenv()


class ImageSearchConfig(BaseSettings):
    """Конфигурация Image Search."""

    WHITE_LIST_SITES: list[str] = Field(
        description='Адрес сайтов белого списка',
        examples=[['www.rbc.ru']],
    )

    BLACK_LIST_SITES: list[str] = Field(
        description='Адрес сайтов черного списка',
        examples=[['tass.ru']],
    )

    model_config = SettingsConfigDict(env_prefix='IMAGE_SEARCH_')


@cache
def get_image_search_config() -> ImageSearchConfig:
    """Получить конфигурацию Image Search.

    Returns:
        Конфигурация для Image Search.
    """
    return ImageSearchConfig()
