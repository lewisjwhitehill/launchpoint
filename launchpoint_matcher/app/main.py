from fastapi import FastAPI

from .database import Base, engine
from .routers import campaigns, creators, recommendations

app = FastAPI(title="Launchpoint Matcher")


@app.on_event("startup")
def on_startup() -> None:
    Base.metadata.create_all(bind=engine)


app.include_router(creators.router)
app.include_router(campaigns.router)
app.include_router(recommendations.router)
