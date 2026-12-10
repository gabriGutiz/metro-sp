from typing import List

from pydantic import BaseModel

from MetroSpApi.domain.models import Stations


class RouteResponse(BaseModel):
    route: List[Stations]
    description: List[str]
