from pydantic import BaseModel, Field
from typing import Optional
from datetime import date as date_type # Import date dari datetime
import datetime 

class EventBase(BaseModel):
    title: str
    date: date_type 
    location: str
    quota: int 

class EventCreate(EventBase):
    pass

class Event(EventBase):
    id: int

    class Config:
        from_attributes = True


class ParticipantBase(BaseModel):
    name: str
    email: str
    event_id: int

class ParticipantCreate(ParticipantBase):
    pass

class Participant(ParticipantBase):
    id: int


    class Config:
        from_attributes = True