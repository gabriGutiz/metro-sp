from typing import List

from MetroSpApi.data import Database
from MetroSpApi.domain.exceptions import ApiException
from MetroSpApi.domain.schemas import RouteResponse
from MetroSpApi.domain.utils import PathFinder


class RoutesService:

    def __init__(self, db: Database):
        self.db = db

    async def get_route(
        self, station_from: int, station_to: int
    ) -> List[RouteResponse]:
        station_from_info = await self.db.get_station_by_id(station_from)
        if not station_from_info:
            raise ApiException(404, f"Station with id {station_from} not found", 2)

        station_to_info = await self.db.get_station_by_id(station_to)
        if not station_to_info:
            raise ApiException(404, f"Station with id {station_to} not found", 2)

        path_finder = PathFinder(self.db, station_from_info, station_to_info)

        solutions = await path_finder.get_solutions()
        response = []
        for solution in solutions:
            sol = []
            for state in solution:
                sol.append(await self.db.get_station_by_id(state))
            response.append(RouteResponse(route=sol, description=[]))

        return response
