"""Main module containing FastAPI Router"""

from fastapi import FastAPI  # , Request

# from datetime import datetime
# from google.cloud import bigquery
from starlette.middleware.cors import CORSMiddleware
# import time
# import os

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

# we can also use this one more customizable to log the api calls instead of log sink
# @app.middleware("http")
# async def log_requests(request: Request, call_next):
#     bq_client = bigquery.Client()
#     start_time = time.time()
#
#     response = await call_next(request)
#
#     # Log to BigQuery
#     if bq_client:
#         process_time = (time.time() - start_time) * 1000
#
#         log_entry = {
#             "timestamp": datetime.utcnow().isoformat(),
#             "method": request.method,
#             "path": request.url.path,
#             "status_code": response.status_code,
#             "ip_address": request.client.host if request.client else None,
#             "user_agent": request.headers.get("user-agent"),
#             "response_time_ms": process_time
#         }
#
#         try:
#             dataset_id = os.getenv("BQ_DATASET", "api_logs")
#             table_id = os.getenv("BQ_TABLE", "requests")
#             table_ref = f"{os.getenv('GOOGLE_CLOUD_PROJECT')}.{dataset_id}.{table_id}"
#
#             errors = bq_client.insert_rows_json(table_ref, [log_entry])
#             if errors:
#                 logging.error(f"BigQuery insert errors: {errors}")
#         except Exception as e:
#             logging.error(f"Error logging to BigQuery: {e}")
#
#     return response
app.include_router(user_router)
