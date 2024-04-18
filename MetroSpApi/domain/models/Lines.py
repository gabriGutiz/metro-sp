
from dataclasses import dataclass

from MetroSpApi.domain.schemas import LineResponse


@dataclass
class Lines:
    id: int
    name: str
    number: int

    def to_line_response(self) -> LineResponse:
        line_response = LineResponse(
            id = self.id,
            number = self.number,
            name = self.name,
            name_b = f'Linha {self.number} - {self.name}'
        )
        return line_response
