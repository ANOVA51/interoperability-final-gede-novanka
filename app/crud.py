from sqlalchemy.orm import Session
from . import models, schemas

# EVENT
def get_events(db: Session):
    return db.query(models.Event).all()

def get_event(db: Session, event_id: int):
    return db.query(models.Event).filter(models.Event.id == event_id).first()

def create_event(db: Session, event: schemas.EventCreate):

    db_event = models.Event(**event.model_dump()) 
    db.add(db_event)
    db.commit()
    db.refresh(db_event)
    return db_event

def delete_event(db: Session, event_id: int):
    db_event = get_event(db, event_id)
    if db_event:
        db.delete(db_event)
        db.commit()
        return True
    return False

# PARTICIPANT
def get_participants(db: Session):
    return db.query(models.Participant).all()

def create_participant(db: Session, participant: schemas.ParticipantCreate):

    db_participant = models.Participant(**participant.model_dump()) 
    db.add(db_participant)
    db.commit()
    db.refresh(db_participant)
    return db_participant