from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

from app.database import create_db
from app.routes import router

app = FastAPI()

create_db()

app.mount("/static", StaticFiles(directory="app/static"), name="static")

app.include_router(router)