from datetime import date

from sqlalchemy.orm import Session
from sqlalchemy import or_

import models


# =========================================================
# EVENT CRUD
# =========================================================

def create_event(db: Session, event_data):
    event = models.Event(
        event_name=event_data.event_name,
        event_type=event_data.event_type,
        event_date=event_data.event_date,
        event_time=event_data.event_time,
        location=event_data.location,
        capacity=event_data.capacity,
        description=event_data.description
    )

    db.add(event)
    db.commit()
    db.refresh(event)

    return event


def get_events(db: Session):
    return db.query(models.Event).order_by(
        models.Event.event_date,
        models.Event.event_time
    ).all()


def get_event(db: Session, event_id: int):
    return db.query(models.Event).filter(
        models.Event.event_id == event_id
    ).first()


def update_event(db: Session, event_id: int, event_data):
    event = get_event(db, event_id)

    if not event:
        return None

    event.event_name = event_data.event_name
    event.event_type = event_data.event_type
    event.event_date = event_data.event_date
    event.event_time = event_data.event_time
    event.location = event_data.location
    event.capacity = event_data.capacity
    event.description = event_data.description

    db.commit()
    db.refresh(event)

    return event


def delete_event(db: Session, event_id: int):
    event = get_event(db, event_id)

    if not event:
        return False

    db.delete(event)
    db.commit()

    return True


def search_events_by_name(db: Session, name: str):
    return db.query(models.Event).filter(
        models.Event.event_name.ilike(f"%{name}%")
    ).all()


def search_events_by_type(db: Session, event_type: str):
    return db.query(models.Event).filter(
        models.Event.event_type.ilike(f"%{event_type}%")
    ).all()


def get_upcoming_events(db: Session):
    return db.query(models.Event).filter(
        models.Event.event_date >= date.today()
    ).order_by(
        models.Event.event_date,
        models.Event.event_time
    ).all()


def get_available_events(db: Session):
    events = get_upcoming_events(db)

    available = []

    for event in events:
        registered_count = db.query(models.Registration).filter(
            models.Registration.event_id == event.event_id,
            models.Registration.status != "Cancelled"
        ).count()

        if registered_count < event.capacity:
            available.append(event)

    return available


# =========================================================
# PARTICIPANT CRUD
# =========================================================

def create_participant(db: Session, participant_data):
    participant = models.Participant(
        name=participant_data.name,
        email=participant_data.email,
        phone=participant_data.phone,
        address=participant_data.address
    )

    db.add(participant)
    db.commit()
    db.refresh(participant)

    return participant


def get_participants(db: Session):
    return db.query(models.Participant).order_by(
        models.Participant.name
    ).all()


def get_participant(db: Session, participant_id: int):
    return db.query(models.Participant).filter(
        models.Participant.participant_id == participant_id
    ).first()


def update_participant(db: Session, participant_id: int, participant_data):
    participant = get_participant(db, participant_id)

    if not participant:
        return None

    participant.name = participant_data.name
    participant.email = participant_data.email
    participant.phone = participant_data.phone
    participant.address = participant_data.address

    db.commit()
    db.refresh(participant)

    return participant


def delete_participant(db: Session, participant_id: int):
    participant = get_participant(db, participant_id)

    if not participant:
        return False

    db.delete(participant)
    db.commit()

    return True


def search_participants_by_name(db: Session, name: str):
    return db.query(models.Participant).filter(
        models.Participant.name.ilike(f"%{name}%")
    ).all()


def search_participants_by_email(db: Session, email: str):
    return db.query(models.Participant).filter(
        models.Participant.email.ilike(f"%{email}%")
    ).all()


# =========================================================
# REGISTRATION CRUD
# =========================================================

def create_registration(db: Session, registration_data):

    event = get_event(db, registration_data.event_id)

    if not event:
        return None, "Event not found"

    participant = get_participant(
        db,
        registration_data.participant_id
    )

    if not participant:
        return None, "Participant not found"

    existing = db.query(models.Registration).filter(
        models.Registration.event_id == registration_data.event_id,
        models.Registration.participant_id == registration_data.participant_id,
        models.Registration.status != "Cancelled"
    ).first()

    if existing:
        return None, "Participant is already registered for this event"

    registered_count = db.query(models.Registration).filter(
        models.Registration.event_id == registration_data.event_id,
        models.Registration.status != "Cancelled"
    ).count()

    if registered_count >= event.capacity:
        return None, "Event capacity is full"

    registration = models.Registration(
        event_id=registration_data.event_id,
        participant_id=registration_data.participant_id,
        registration_date=registration_data.registration_date,
        status=registration_data.status
    )

    db.add(registration)
    db.commit()
    db.refresh(registration)

    return registration, None


def get_registrations(db: Session):
    return db.query(models.Registration).order_by(
        models.Registration.registration_id.desc()
    ).all()


def get_registration(db: Session, registration_id: int):
    return db.query(models.Registration).filter(
        models.Registration.registration_id == registration_id
    ).first()


def update_registration(
    db: Session,
    registration_id: int,
    registration_data
):
    registration = get_registration(db, registration_id)

    if not registration:
        return None, "Registration not found"

    event = get_event(db, registration_data.event_id)

    if not event:
        return None, "Event not found"

    participant = get_participant(
        db,
        registration_data.participant_id
    )

    if not participant:
        return None, "Participant not found"

    if registration_data.status != "Cancelled":
        registered_count = db.query(models.Registration).filter(
            models.Registration.event_id == registration_data.event_id,
            models.Registration.status != "Cancelled",
            models.Registration.registration_id != registration_id
        ).count()

        if registered_count >= event.capacity:
            return None, "Event capacity is full"

    registration.event_id = registration_data.event_id
    registration.participant_id = registration_data.participant_id
    registration.registration_date = registration_data.registration_date
    registration.status = registration_data.status

    db.commit()
    db.refresh(registration)

    return registration, None


def cancel_registration(db: Session, registration_id: int):
    registration = get_registration(db, registration_id)

    if not registration:
        return None

    registration.status = "Cancelled"

    db.commit()
    db.refresh(registration)

    return registration


def delete_registration(db: Session, registration_id: int):
    registration = get_registration(db, registration_id)

    if not registration:
        return False

    db.delete(registration)
    db.commit()

    return True


def search_registrations(
    db: Session,
    participant_name=None,
    event_name=None
):
    query = db.query(models.Registration).join(
        models.Participant
    ).join(
        models.Event
    )

    if participant_name:
        query = query.filter(
            models.Participant.name.ilike(
                f"%{participant_name}%"
            )
        )

    if event_name:
        query = query.filter(
            models.Event.event_name.ilike(
                f"%{event_name}%"
            )
        )

    return query.all()


def get_event_participants(db: Session, event_id: int):
    registrations = db.query(models.Registration).filter(
        models.Registration.event_id == event_id,
        models.Registration.status != "Cancelled"
    ).all()

    return [
        registration.participant
        for registration in registrations
    ]


def get_participant_events(db: Session, participant_id: int):
    registrations = db.query(models.Registration).filter(
        models.Registration.participant_id == participant_id,
        models.Registration.status != "Cancelled"
    ).all()

    return [
        registration.event
        for registration in registrations
    ]