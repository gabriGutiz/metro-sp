from typing import List

from fastapi import APIRouter, Depends

from MetroSpApi.data import Database
from MetroSpApi.domain.schemas import StationResponse
from MetroSpApi.domain.schemas.stations_schemas import StationDetailsResponse
from MetroSpApi.services import StationsService

router = APIRouter(prefix="/stations", tags=["Stations"])


def get_service() -> StationsService:
    db = Database()
    return StationsService(db)


@router.get("/", response_model=List[StationResponse], status_code=200)
async def get_stations(service: StationsService = Depends(get_service)):
    response = await service.get_stations()
    return response


@router.get("/{station_id}", response_model=StationDetailsResponse, status_code=200)
async def get_station(
    station_id: int = None, service: StationsService = Depends(get_service)
):
    response = await service.get_station(station_id)
    return response
