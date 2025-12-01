"""Проверка изображений по спискам."""
import io

import imagehash
from PIL import Image

from src.models import CheckImageModel
from src.utils import ImageSearch


class ImageChecker:

    def __init__(self) -> None:
        self._image_search = ImageSearch()

    async def check_valid_image(self, image: bytes, threshold: float = 5) -> CheckImageModel:
        """Проверка изображения.

        Args:
            image: Изображение для проверки.
            threshold: Порог совпадения.

        Returns:
            Результат проверки.
        """
        image_from_bytes = Image.open(io.BytesIO(image))

        white_images = await self._image_search.search_images_white(image)
        black_images = await self._image_search.search_images_black(image)

        is_exist_in_white_list = False
        for white_image in white_images:
            hash0 = imagehash.average_hash(image_from_bytes)
            hash1 = imagehash.average_hash(white_image)
            hashDiff = hash0 - hash1
            print(hashDiff)
            if hashDiff < threshold:
                is_exist_in_white_list = True
                break

        is_exist_in_black_list = False
        for black_image in black_images:
            hash0 = imagehash.average_hash(image_from_bytes)
            hash1 = imagehash.average_hash(black_image)
            hashDiff = hash0 - hash1
            print(hashDiff)
            if hashDiff < threshold:
                is_exist_in_black_list = True
                break

        # del vector_storage
        return CheckImageModel(
            is_exist_in_white_list=is_exist_in_white_list,
            is_exist_in_black_list=is_exist_in_black_list,
        )
