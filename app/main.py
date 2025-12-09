# app/main.py
from contextlib import asynccontextmanager
from fastapi import FastAPI
from .database import create_db_and_tables, engine
from .routes import router

@asynccontextmanager
async def lifespan(app: FastAPI):
    create_db_and_tables()
    yield
    engine.dispose()
    
app = FastAPI(lifespan=lifespan)

# Register the routes we defined in routes.py
app.include_router(router)