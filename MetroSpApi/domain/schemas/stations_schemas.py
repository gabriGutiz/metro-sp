from typing import List

from pydantic import BaseModel

from MetroSpApi.domain.models import Lines


class StationResponse(BaseModel):
    id: int
    name: str
    lines: List[Lines]


class StationDetailsResponse(BaseModel):
    id: int
    name: str
    lines: List[Lines]
    connections: List[int]
