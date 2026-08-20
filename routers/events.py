from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

import crud
import schemas
from database import get_db

router = APIRouter(
    prefix="/events",
    tags=["Events"]
)


@router.post("/", response_model=schemas.EventResponse)
def create_event(
    event: schemas.EventCreate,
    db: Session = Depends(get_db)
):
    if event.capacity <= 0:
        raise HTTPException(
            status_code=400,
            detail="Capacity must be greater than zero"
        )

    return crud.create_event(db, event)


@router.get("/", response_model=list[schemas.EventResponse])
def get_events(db: Session = Depends(get_db)):
    return crud.get_events(db)


@router.get("/search", response_model=list[schemas.EventResponse])
def search_event(
    name: str,
    db: Session = Depends(get_db)
):
    return crud.search_events_by_name(db, name)


@router.get("/type/{event_type}", response_model=list[schemas.EventResponse])
def search_event_type(
    event_type: str,
    db: Session = Depends(get_db)
):
    return crud.search_events_by_type(db, event_type)


@router.get("/upcoming", response_model=list[schemas.EventResponse])
def upcoming_events(db: Session = Depends(get_db)):
    return crud.get_upcoming_events(db)


@router.get("/available", response_model=list[schemas.EventResponse])
def available_events(db: Session = Depends(get_db)):
    return crud.get_available_events(db)


@router.get("/{event_id}", response_model=schemas.EventResponse)
def get_event(
    event_id: int,
    db: Session = Depends(get_db)
):
    event = crud.get_event(db, event_id)

    if not event:
        raise HTTPException(
            status_code=404,
            detail="Event not found"
        )

    return event


@router.put("/{event_id}", response_model=schemas.EventResponse)
def update_event(
    event_id: int,
    event: schemas.EventUpdate,
    db: Session = Depends(get_db)
):
    updated = crud.update_event(db, event_id, event)

    if not updated:
        raise HTTPException(
            status_code=404,
            detail="Event not found"
        )

    return updated


@router.delete("/{event_id}")
def delete_event(
    event_id: int,
    db: Session = Depends(get_db)
):
    deleted = crud.delete_event(db, event_id)

    if not deleted:
        raise HTTPException(
            status_code=404,
            detail="Event not found"
        )

    return {
        "message": "Event deleted successfully"
    }