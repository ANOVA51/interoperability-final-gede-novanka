from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles  # ⬅️ Tambahkan ini
from . import models, database
from .routes import events, participants

models.Base.metadata.create_all(bind=database.engine)

app = FastAPI(title="Campus Event Registration API")


app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


app.include_router(events.router)
app.include_router(participants.router)

# Tambahkan route untuk serve frontend (statis)
app.mount("/frontend", StaticFiles(directory="frontend"), name="frontend")
