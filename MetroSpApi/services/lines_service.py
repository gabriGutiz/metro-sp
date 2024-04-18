
from typing import List

from MetroSpApi.data import Database
from MetroSpApi.domain.schemas import LineResponse


class LinesService:

    def __init__(self, db: Database):
        self.db = db


    async def get_lines(self) -> List[LineResponse]:
        lines = await self.db.get_lines()
        return [line.to_line_response() for line in lines]
