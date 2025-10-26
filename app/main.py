"""Main module containing FastAPI Router"""

from fastapi import FastAPI
from starlette.middleware.cors import CORSMiddleware

from endpoints.user_router import router as user_router
from models.declarative_base import Base
from settings.db import engine
import logging
import google.cloud.logging

logging.basicConfig(level=logging.INFO)
google.cloud.logging.Client().setup_logging()

origins = ["*"]


app = FastAPI(
    title="FastAPI swagger",
    description="Swagger FastAPI",
    summary="This swagger allow you to try the endpoints",
)

try:
    # Table automatically created here from models.User class
    Base.metadata.create_all(bind=engine)
except Exception:
    pass

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
app.include_router(user_router)
