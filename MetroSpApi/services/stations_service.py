
from typing import List

from MetroSpApi.data import Database
from MetroSpApi.domain.exceptions import ApiException
from MetroSpApi.domain.models import Lines, Stations
from MetroSpApi.domain.schemas import LineResponse
from MetroSpApi.domain.schemas.stations_schemas import StationDetailsResponse, StationResponse


class StationsService:

    def __init__(self, db: Database):
        self.db = db


    async def get_stations(self) -> List[StationResponse]:
        stations = await self.db.get_stations()

        response = []
        for station in stations:
            lines = await self.db.get_lines_from_station(station.id)
            response.append(to_station_response(station, lines))

        return response


    async def get_station(self, station_id: str) -> StationDetailsResponse:
        station = await self.db.get_station_by_id(station_id)

        if not station:
            raise ApiException(404, 'Station doesn\'t exists', 1)
        
        lines = await self.db.get_lines_from_station(station.id)
        connections = await self.db.get_station_connections(station.id)

        return StationDetailsResponse(
            id = station.id,
            name = station.name,
            lines = lines,
            connections = connections
        )


def to_station_response(self: Stations, lines: List[Lines]):
    station_response = StationResponse(
        id = self.id,
        name = self.name,
        lines = lines
    )
    return station_response
