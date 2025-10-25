from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from .. import models, schemas, database

router = APIRouter(tags=["Participants"])

#
@router.get("/participants", response_model=list[schemas.Participant])
def get_participants(db: Session = Depends(database.get_db)):
    return db.query(models.Participant).all()


@router.post("/register", response_model=schemas.Participant)
def register_participant(participant: schemas.ParticipantCreate, db: Session = Depends(database.get_db)):

    event = db.query(models.Event).filter(models.Event.id == participant.event_id).first()
    if not event:
        raise HTTPException(status_code=404, detail="Event not found")

    new_participant = models.Participant(**participant.dict())
    db.add(new_participant)
    db.commit()
    db.refresh(new_participant)
    return new_participant
