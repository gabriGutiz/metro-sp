
from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware

from MetroSpApi.controller.router import router
from MetroSpApi.config import API_PREFIX, ALLOWED_HOSTS


def get_application() -> FastAPI:
    ''' Configure, start and return the application '''
    
    application = FastAPI(title='São Paulo Subway')

    ## Generate database tables
    # Base.metadata.create_all(bind=engine)

    ## Mapping api routes
    application.include_router(router, prefix=API_PREFIX)

    ## Add exception handlers
    # application.add_exception_handler(HTTPException, http_error_handler)

    ## Allow cors
    application.add_middleware(
        CORSMiddleware,
        allow_origins=ALLOWED_HOSTS or ["*"],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )
    
    return application
