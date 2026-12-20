from fastapi import FastAPI
from app.database.database import Base, engine
from app.api.v1.router import api_router

def create_app():
    app = FastAPI(
        title="Blackened Camisetas API",
        version="0.1.0",
    )
    Base.metadata.create_all(bind=engine)

    @app.get("/",)
    async def root() -> dict:
        return { "message": "Bienvenidos a la API de Blackened" }

    # Endpoints
    app.include_router(api_router)

    return app




