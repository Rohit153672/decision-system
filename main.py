from fastapi import FastAPI
from api.routes import router
from models.database import engine
from models.models import Base

app = FastAPI(
    title="Workflow Decision Platform",
    version="1.0"
)

Base.metadata.create_all(bind=engine)

app.include_router(router)