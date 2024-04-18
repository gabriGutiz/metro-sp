
from pydantic import BaseModel


class LineResponse(BaseModel):
    id: int
    number: int
    name: str
    name_b: str
