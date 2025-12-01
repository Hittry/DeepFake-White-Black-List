"""Запросы для проверки изображений."""

from fastapi import APIRouter, Depends, UploadFile
from starlette import status

from src.models import CheckImageModel
from src.service import ImageChecker

check_image_router = APIRouter(
    prefix="/api/v1/check-image",
    tags=["Проверить изображение"],
)


@check_image_router.post(
    "",
    status_code=status.HTTP_201_CREATED,
    response_model=CheckImageModel,
    summary="Проверить изображение",
)
async def post_check_image_endpoint(
    file: UploadFile,
    service: ImageChecker = Depends(),
) -> CheckImageModel:
    content = await file.read()
    resp = await service.check_valid_image(content)
    return resp
