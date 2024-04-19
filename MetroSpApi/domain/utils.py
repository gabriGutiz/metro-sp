
from typing import List
from MetroSpApi.data.SqliteDatabase import Database
from MetroSpApi.domain.schemas.routes_schemas import RouteResponse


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
    def __init__(self, db: Database, station_from: int, station_to: int):
        self.db = db
        self.station_from = station_from
        self.station_to = station_to
        self.solutions: List[Tree] = []


    async def _get_possible_paths(self, station_id) -> List[int]:
        stations = await self.db.get_station_connections(station_id)
        return [int(st) for st in stations]


    def _is_destination(self, id_station: int) -> bool:
        return id_station == self.station_to


    def _calculate_heuristic(self, state: int) -> float:
        return 1.1


    async def _solve(self, node) -> Tree:
        new_nodes = []
        possible_states = await self._get_possible_paths(node.state)
        for possible_state in possible_states:
            if self._is_destination(possible_state):
                return node.new_state(possible_state)
            if possible_state in node.get_positions():
                continue
            new_nodes.append(node.new_state(possible_state))

        new_nodes = sorted(new_nodes, key=lambda x: self._calculate_heuristic(x.state))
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

        new_nodes = sorted(new_nodes, key=lambda x: self._calculate_heuristic(x.state))
        for new_node in new_nodes:
            solution = await self._solve_multiple(new_node)
            if solution:
                if len(self.solutions) >= 3:
                    return None
                self.solutions.append(solution)

        return None


    async def solve(self) -> Tree:
        start = Tree(self.station_from)
        return await self._solve(start)


    async def get_solutions(self) -> List[List[int]]:
        start = Tree(self.station_from)
        await self._solve_multiple(start)

        return [t.get_positions() for t in self.solutions]
