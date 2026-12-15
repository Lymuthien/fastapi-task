from fastapi import FastAPI

from transaction_api_service.web.api.router import api_router
from transaction_api_service.web.lifespan import lifespan_setup


def get_app() -> FastAPI:
    """
    Get FastAPI application.

    This is the main constructor of an application.

    :return: application.
    """
    app = FastAPI(
        title="transaction_api_service",
        lifespan=lifespan_setup,
    )

    app.include_router(router=api_router, prefix="/api")

    return app
