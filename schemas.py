from datetime import date, time
from typing import Optional

from pydantic import BaseModel, ConfigDict


# ---------------- EVENTS ----------------

class EventBase(BaseModel):
    event_name: str
    event_type: str
    event_date: date
    event_time: time
    location: str
    capacity: int
    description: Optional[str] = None


class EventCreate(EventBase):
    pass


class EventUpdate(EventBase):
    pass


class EventResponse(EventBase):
    event_id: int

    model_config = ConfigDict(from_attributes=True)


# ---------------- PARTICIPANTS ----------------

class ParticipantBase(BaseModel):
    name: str
    email: str
    phone: str
    address: Optional[str] = None


class ParticipantCreate(ParticipantBase):
    pass


class ParticipantUpdate(ParticipantBase):
    pass


class ParticipantResponse(ParticipantBase):
    participant_id: int

    model_config = ConfigDict(from_attributes=True)


# ---------------- REGISTRATIONS ----------------

class RegistrationCreate(BaseModel):
    event_id: int
    participant_id: int
    registration_date: date
    status: str = "Registered"


class RegistrationUpdate(BaseModel):
    event_id: int
    participant_id: int
    registration_date: date
    status: str


class RegistrationResponse(BaseModel):
    registration_id: int
    event_id: int
    participant_id: int
    registration_date: date
    status: str

    model_config = ConfigDict(from_attributes=True)