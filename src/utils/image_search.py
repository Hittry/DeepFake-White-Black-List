"""Поиск изображений из белых и черных списков."""
import io

import requests
from PicImageSearch.sync import Yandex as YandexSync
from PIL import ImageFile, Image

from src.configs import get_image_search_config


class ImageSearch:

    def __init__(self) -> None:
        self.__image_search_conf = get_image_search_config()
        self._search_cli = YandexSync()

    async def search_images_white(self, image: bytes, num_images: int = 5) -> list[ImageFile]:
        """Поиск изображений белый список.

        Args:
            image: Изображение для поиска.
            num_images: Число изображений для поиска.

        Returns:
            Список изображений из белого списка.
        """
        results = []
        white_list = self.__image_search_conf.WHITE_LIST_SITES
        for site in white_list:
            response = await self._search_cli.search(file=image, site=site)
            if not response:
                continue

            for index, instance in enumerate(response.raw):
                if index > num_images:
                    break

                link = instance.thumbnail
                print('white')
                print(link)
                img_data = requests.get(link).content
                image_from_bytes = Image.open(io.BytesIO(img_data))
                results.append(image_from_bytes)
        return results

    async def search_images_black(self, image: bytes, num_images: int = 5) -> list[ImageFile]:
        """Поиск изображений черный список.

        Args:
            image: Изображение для поиска.
            num_images: Число изображений для поиска.

        Returns:
            Список изображений из черного списка.
        """
        results = []
        black_list = self.__image_search_conf.BLACK_LIST_SITES
        for site in black_list:
            response = await self._search_cli.search(file=image, site=site)
            if not response:
                continue

            for index, instance in enumerate(response.raw):
                if index > num_images:
                    break

                link = instance.thumbnail
                print('black')
                print(link)
                img_data = requests.get(link).content
                image_from_bytes = Image.open(io.BytesIO(img_data))
                results.append(image_from_bytes)
        return results
