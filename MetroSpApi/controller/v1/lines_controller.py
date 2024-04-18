
from fastapi import APIRouter, Depends
from typing import List

from MetroSpApi.domain.schemas.lines_schemas import LineResponse
from MetroSpApi.services import LinesService
from MetroSpApi.data import Database


router = APIRouter(prefix='/lines', tags=['Lines'])


def get_service() -> LinesService:
    db = Database()
    return LinesService(db)


@router.get('/', response_model=List[LineResponse], status_code=200)
async def get_lines(service: LinesService = Depends(get_service)):
    response = await service.get_lines()
    return response
