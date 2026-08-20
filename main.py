from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from database import Base, engine
from routers import events
from routers import participants
from routers import registrations

import models
from datetime import date


# =========================================================
# CREATE DATABASE TABLES
# =========================================================

Base.metadata.create_all(bind=engine)


# =========================================================
# FASTAPI APPLICATION
# =========================================================

app = FastAPI(
    title="Event Management System",
    description="FastAPI Event Management System",
    version="1.0.0"
)


# =========================================================
# STATIC FILES
# =========================================================

app.mount(
    "/static",
    StaticFiles(directory="static"),
    name="static"
)


# =========================================================
# JINJA2 TEMPLATES
# =========================================================

templates = Jinja2Templates(
    directory="templates"
)


# =========================================================
# API ROUTERS
# =========================================================

app.include_router(events.router)
app.include_router(participants.router)
app.include_router(registrations.router)


# =========================================================
# HTML PAGES
# =========================================================

@app.get("/")
def home(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={}
    )


@app.get("/events-page")
def events_page(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="events.html",
        context={}
    )


@app.get("/participants-page")
def participants_page(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="participants.html",
        context={}
    )


@app.get("/registrations-page")
def registrations_page(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="registrations.html",
        context={}
    )


# =========================================================
# DASHBOARD API
# =========================================================

@app.get("/api/dashboard")
def dashboard():

    from database import SessionLocal

    db = SessionLocal()

    try:

        # -------------------------------------------------
        # TOTAL EVENTS
        # -------------------------------------------------

        event_count = db.query(models.Event).count()


        # -------------------------------------------------
        # TOTAL PARTICIPANTS
        # -------------------------------------------------

        participant_count = db.query(
            models.Participant
        ).count()


        # -------------------------------------------------
        # TOTAL ACTIVE REGISTRATIONS
        # -------------------------------------------------

        registration_count = db.query(
            models.Registration
        ).filter(
            models.Registration.status != "Cancelled"
        ).count()


        # -------------------------------------------------
        # UPCOMING EVENTS
        # -------------------------------------------------

        upcoming = db.query(
            models.Event
        ).filter(
            models.Event.event_date >= date.today()
        ).order_by(
            models.Event.event_date,
            models.Event.event_time
        ).all()


        # -------------------------------------------------
        # AVAILABLE EVENTS
        # -------------------------------------------------

        available_events = []

        for event in upcoming:

            registration_count_for_event = db.query(
                models.Registration
            ).filter(
                models.Registration.event_id == event.event_id,
                models.Registration.status != "Cancelled"
            ).count()

            if registration_count_for_event < event.capacity:
                available_events.append(event)


        # -------------------------------------------------
        # RESPONSE
        # -------------------------------------------------

        return {

            "total_events": event_count,

            "total_participants": participant_count,

            "total_registrations": registration_count,

            "upcoming_events": [

                {
                    "event_id": event.event_id,
                    "event_name": event.event_name,
                    "event_date": str(event.event_date),
                    "event_time": str(event.event_time),
                    "location": event.location
                }

                for event in upcoming[:5]

            ],

            "available_events": len(available_events)

        }

    finally:

        db.close()