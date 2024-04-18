
from fastapi import Request
from fastapi.responses import JSONResponse

from MetroSpApi.domain.exceptions import ApiException


async def http_error_handler(_: Request, exc: ApiException) -> JSONResponse:
    ''' Personalize response when ApiException '''
    return JSONResponse(status_code=exc.status_code, content=exc.to_dict())
