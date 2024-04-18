
from .lines_controller import router as lines_router

from fastapi import APIRouter
from MetroSpApi.config import V1_PREFIX


router = APIRouter(prefix=V1_PREFIX)
router.include_router(lines_router)
