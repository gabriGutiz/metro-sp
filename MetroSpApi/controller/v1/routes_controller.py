from typing import List

from fastapi import APIRouter, Depends

from MetroSpApi.data import Database
from MetroSpApi.domain.schemas import RouteResponse
from MetroSpApi.services import RoutesService

router = APIRouter(prefix="/routes", tags=["routes"])


def get_service() -> RoutesService:
    db = Database()
    return RoutesService(db)


@router.get(
    "/{station_from}/{station_to}", response_model=List[RouteResponse], status_code=200
)
async def get_lines(
    station_from: int, station_to: int, service: RoutesService = Depends(get_service)
):
    response = await service.get_route(station_from, station_to)
    return response
