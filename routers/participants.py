from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

import crud
import schemas
from database import get_db

router = APIRouter(
    prefix="/participants",
    tags=["Participants"]
)


@router.post("/", response_model=schemas.ParticipantResponse)
def create_participant(
    participant: schemas.ParticipantCreate,
    db: Session = Depends(get_db)
):
    try:
        return crud.create_participant(db, participant)

    except IntegrityError:
        db.rollback()

        raise HTTPException(
            status_code=400,
            detail="Email already exists"
        )


@router.get("/", response_model=list[schemas.ParticipantResponse])
def get_participants(db: Session = Depends(get_db)):
    return crud.get_participants(db)


@router.get("/search", response_model=list[schemas.ParticipantResponse])
def search_participant(
    name: str = None,
    email: str = None,
    db: Session = Depends(get_db)
):
    if name:
        return crud.search_participants_by_name(db, name)

    if email:
        return crud.search_participants_by_email(db, email)

    return crud.get_participants(db)


@router.get("/{participant_id}", response_model=schemas.ParticipantResponse)
def get_participant(
    participant_id: int,
    db: Session = Depends(get_db)
):
    participant = crud.get_participant(
        db,
        participant_id
    )

    if not participant:
        raise HTTPException(
            status_code=404,
            detail="Participant not found"
        )

    return participant


@router.put(
    "/{participant_id}",
    response_model=schemas.ParticipantResponse
)
def update_participant(
    participant_id: int,
    participant: schemas.ParticipantUpdate,
    db: Session = Depends(get_db)
):
    try:
        updated = crud.update_participant(
            db,
            participant_id,
            participant
        )

        if not updated:
            raise HTTPException(
                status_code=404,
                detail="Participant not found"
            )

        return updated

    except IntegrityError:
        db.rollback()

        raise HTTPException(
            status_code=400,
            detail="Email already exists"
        )


@router.delete("/{participant_id}")
def delete_participant(
    participant_id: int,
    db: Session = Depends(get_db)
):
    deleted = crud.delete_participant(
        db,
        participant_id
    )

    if not deleted:
        raise HTTPException(
            status_code=404,
            detail="Participant not found"
        )

    return {
        "message": "Participant deleted successfully"
    }