
import geopy.distance as gd
from typing import List

from MetroSpApi.data.SqliteDatabase import Database
from MetroSpApi.domain.models import Stations


class Tree:
    def __init__(self, state):
        self.state = state
        self.nodes = []
        self.path = [state]


    def get_positions(self):
        return self.path


    def new_state(self, state):
        new_tree = Tree(state)

        new_tree.nodes = []
        new_tree.path = self.path + [state]

        return new_tree


    def path_size(self):
        return len(self.path) - 1


    def __str__(self):
        return '-'.join([str(p) for p in self.path])


class PathFinder:
    def __init__(self, db: Database, station_from: Stations, station_to: Stations):
        self.db = db
        self.station_from = station_from
        self.lines_to = []
        self.station_to = station_to
        self.solutions: List[Tree] = []


    async def _get_possible_paths(self, station_id) -> List[int]:
        stations = await self.db.get_station_connections(station_id)
        return [int(st) for st in stations]


    def _is_destination(self, id_station: int) -> bool:
        return id_station == self.station_to.id


    async def _is_same_line_as_destination(self, station: Stations) -> bool:
        lines = await self.db.get_lines_from_station(station.id)
        for line in lines:
            if line in self.lines_to:
                return True
        return False


    async def _calculate_heuristic(self, state: int) -> float:
        station = await self.db.get_station_by_id(state)
        return gd.geodesic(
            (station.latitide, station.longitude),
            (self.station_to.latitide, self.station_to.longitude)
        ).km + (-2 if await self._is_same_line_as_destination(station) else 0)


    async def _sorted_states(self, states: List[Tree]) -> List[Tree]:
        st = sorted(
            [(await self._calculate_heuristic(state.state), state) for state in states],
            key=lambda x: x[0]
        )
        
        return [s[1] for s in st]


    async def _solve(self, node) -> Tree:
        new_nodes = []
        possible_states = await self._get_possible_paths(node.state)
        for possible_state in possible_states:
            if self._is_destination(possible_state):
                return node.new_state(possible_state)
            if possible_state in node.get_positions():
                continue
            new_nodes.append(node.new_state(possible_state))

        new_nodes = await self._sorted_states(new_nodes)
        if not new_nodes:
            return None

        for new_node in new_nodes:
            solution = await self._solve(new_node)
            if solution:
                return solution

        return None


    async def _solve_multiple(self, node) -> Tree:
        new_nodes = []
        possible_states = await self._get_possible_paths(node.state)
        for possible_state in possible_states:
            if self._is_destination(possible_state):
                return node.new_state(possible_state)
            if possible_state in node.get_positions():
                continue
            new_nodes.append(node.new_state(possible_state))

        if not new_nodes:
            return None

        new_nodes = await self._sorted_states(new_nodes)
        for new_node in new_nodes:
            solution = await self._solve_multiple(new_node)
            if solution:
                if len(self.solutions) >= 3:
                    return None
                self.solutions.append(solution)

        return None


    async def solve(self) -> Tree:
        self.lines_to = await self.db.get_lines_from_station(self.station_to.id)
        start = Tree(self.station_from.id)
        return await self._solve(start)


    async def get_solutions(self) -> List[List[int]]:
        self.lines_to = await self.db.get_lines_from_station(self.station_to.id)
        start = Tree(self.station_from.id)
        await self._solve_multiple(start)

        return [t.get_positions() for t in self.solutions]
