from fastapi import FastAPI, Depends
from app.routes import auth, wallet, tx, events, health

def create_app() -> FastAPI:
    app = FastAPI(title="BlockPulse API", version="0.1.0")
    app.include_router(health.router, tags=["health"])
    app.include_router(auth.router, prefix="/auth", tags=["auth"])
    app.include_router(wallet.router, prefix="/wallet", tags=["wallet"])
    app.include_router(tx.router, prefix="/tx", tags=["transaction"])
    app.include_router(events.router, prefix="/events", tags=["events"])
    return app

app = create_app()
