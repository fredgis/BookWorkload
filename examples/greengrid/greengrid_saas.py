import os

from auth import require_scope
from fastapi import Depends, FastAPI
from fastapi.middleware.cors import CORSMiddleware
from scoring import Portfolio, score_portfolio


def create_app() -> FastAPI:
    app = FastAPI(title="GreenGrid Scoring")
    if origin := os.getenv("WORKLOAD_ORIGIN"):
        app.add_middleware(
            CORSMiddleware,
            allow_origins=[origin],
            allow_methods=["POST"],
            allow_headers=["Authorization", "Content-Type"],
        )

    @app.get("/health")
    def health() -> dict:
        return {"status": "ok"}

    @app.post("/score", dependencies=[Depends(require_scope("score.run"))])
    def score(body: Portfolio) -> dict:
        return score_portfolio(body)

    return app
