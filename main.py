from fastapi import FastAPI

from app.api.rewards import router as rewards_router
from app.api.users import router as users_router
from app.api.auth import router as auth_router


app = FastAPI(
    title="Mini Reward Services",
    description="A reward points and virtual wallet API",
    version="1.0.0",
)

app.include_router(rewards_router)
app.include_router(users_router)
app.include_router(auth_router)


@app.get("/")
def home():
    return {
        "message": "Mini Reward Services API is running"
    }