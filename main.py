from fastapi import FastAPI

import models

from database import Base, engine
from routers import (
    auth,
    members,
    subscriptions,
    payments,
    reports
)

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Subscription & Membership Management System"
)

app.include_router(auth.router)
app.include_router(members.router)
app.include_router(subscriptions.router)
app.include_router(payments.router)
app.include_router(reports.router)


@app.get("/")
def home():
    return {
        "message": "Subscription & Membership Management System API"
    }