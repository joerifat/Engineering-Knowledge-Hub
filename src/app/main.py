import logging

from fastapi import FastAPI

from app.helpers.config import settings
from app.helpers.logging import setup_logging
from app.helpers.exceptions import global_exception_handler

setup_logging()
logger=logging.getLogger(__name__)


app = FastAPI(
    title="Engineering Knowledge Hub",
    version="0.1.0"
)

app.add_exception_handler(
    Exception,
    global_exception_handler
)



@app.get("/health")
async def health_check():
    logger.info("Health Check requested!")

    return {
        "status":"ok",
        "APP_NAME": settings.APP_NAME,
        "VERSION": settings.APP_VERSION
    }
