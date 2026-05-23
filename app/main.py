from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.routes import router
from app.api.upload_routes import router as upload_router

from app.services.sql_service import initialize_database

app = FastAPI()

# CREATE TABLES
initialize_database()

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ROUTES
app.include_router(router)
app.include_router(upload_router)