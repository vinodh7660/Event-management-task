from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

import crud
import schemas
from database import get_db

router = APIRouter(
    prefix="/registrations",
    tags=["Registrations"]
)


@router.post("/")
def create_registration(
    registration: schemas.RegistrationCreate,
    db: Session = Depends(get_db)
):
    result, error = crud.create_registration(
        db,
        registration
    )

    if error:
        raise HTTPException(
            status_code=400,
            detail=error
        )

    return result


@router.get("/")
def get_registrations(
    db: Session = Depends(get_db)
):
    registrations = crud.get_registrations(db)

    return [
        {
            "registration_id": r.registration_id,
            "event_id": r.event_id,
            "event_name": r.event.event_name,
            "participant_id": r.participant_id,
            "participant_name": r.participant.name,
            "registration_date": str(r.registration_date),
            "status": r.status
        }
        for r in registrations
    ]


@router.get("/search")
def search_registration(
    participant_name: str = None,
    event_name: str = None,
    db: Session = Depends(get_db)
):
    registrations = crud.search_registrations(
        db,
        participant_name,
        event_name
    )

    return [
        {
            "registration_id": r.registration_id,
            "event_id": r.event_id,
            "event_name": r.event.event_name,
            "participant_id": r.participant_id,
            "participant_name": r.participant.name,
            "registration_date": str(r.registration_date),
            "status": r.status
        }
        for r in registrations
    ]


@router.get("/{registration_id}")
def get_registration(
    registration_id: int,
    db: Session = Depends(get_db)
):
    registration = crud.get_registration(
        db,
        registration_id
    )

    if not registration:
        raise HTTPException(
            status_code=404,
            detail="Registration not found"
        )

    return {
        "registration_id": registration.registration_id,
        "event_id": registration.event_id,
        "event_name": registration.event.event_name,
        "participant_id": registration.participant_id,
        "participant_name": registration.participant.name,
        "registration_date": str(registration.registration_date),
        "status": registration.status
    }


@router.put("/{registration_id}")
def update_registration(
    registration_id: int,
    registration: schemas.RegistrationUpdate,
    db: Session = Depends(get_db)
):
    result, error = crud.update_registration(
        db,
        registration_id,
        registration
    )

    if error:
        raise HTTPException(
            status_code=400,
            detail=error
        )

    return result


@router.patch("/{registration_id}/cancel")
def cancel_registration(
    registration_id: int,
    db: Session = Depends(get_db)
):
    registration = crud.cancel_registration(
        db,
        registration_id
    )

    if not registration:
        raise HTTPException(
            status_code=404,
            detail="Registration not found"
        )

    return {
        "message": "Registration cancelled successfully"
    }


@router.delete("/{registration_id}")
def delete_registration(
    registration_id: int,
    db: Session = Depends(get_db)
):
    deleted = crud.delete_registration(
        db,
        registration_id
    )

    if not deleted:
        raise HTTPException(
            status_code=404,
            detail="Registration not found"
        )

    return {
        "message": "Registration deleted successfully"
    }


@router.get("/event/{event_id}/participants")
def event_participants(
    event_id: int,
    db: Session = Depends(get_db)
):
    participants = crud.get_event_participants(
        db,
        event_id
    )

    return participants


@router.get("/participant/{participant_id}/events")
def participant_events(
    participant_id: int,
    db: Session = Depends(get_db)
):
    events = crud.get_participant_events(
        db,
        participant_id
    )

    return events