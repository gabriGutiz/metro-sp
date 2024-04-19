
from .lines_controller import router as lines_router
from .stations_controller import router as stations_router
from .routes_controller import router as routes_router

from fastapi import APIRouter
from MetroSpApi.config import V1_PREFIX


router = APIRouter(prefix=V1_PREFIX)
router.include_router(lines_router)
router.include_router(stations_router)
router.include_router(routes_router)
