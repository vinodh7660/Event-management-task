from sqlalchemy import Column, Integer, String, Date, Time, Text, ForeignKey
from sqlalchemy.orm import relationship

from database import Base


class Event(Base):
    __tablename__ = "events"

    event_id = Column(Integer, primary_key=True, index=True)
    event_name = Column(String(150), nullable=False)
    event_type = Column(String(100), nullable=False)
    event_date = Column(Date, nullable=False)
    event_time = Column(Time, nullable=False)
    location = Column(String(200), nullable=False)
    capacity = Column(Integer, nullable=False)
    description = Column(Text)

    registrations = relationship(
        "Registration",
        back_populates="event",
        cascade="all, delete-orphan"
    )


class Participant(Base):
    __tablename__ = "participants"

    participant_id = Column(Integer, primary_key=True, index=True)
    name = Column(String(150), nullable=False)
    email = Column(String(150), unique=True, nullable=False)
    phone = Column(String(30), nullable=False)
    address = Column(String(300))

    registrations = relationship(
        "Registration",
        back_populates="participant",
        cascade="all, delete-orphan"
    )


class Registration(Base):
    __tablename__ = "registrations"

    registration_id = Column(Integer, primary_key=True, index=True)

    event_id = Column(
        Integer,
        ForeignKey("events.event_id", ondelete="CASCADE"),
        nullable=False
    )

    participant_id = Column(
        Integer,
        ForeignKey("participants.participant_id", ondelete="CASCADE"),
        nullable=False
    )

    registration_date = Column(Date, nullable=False)
    status = Column(String(50), default="Registered", nullable=False)

    event = relationship(
        "Event",
        back_populates="registrations"
    )

    participant = relationship(
        "Participant",
        back_populates="registrations"
    )