from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from .. import models, schemas, database, crud
from ..auth import verify_admin  

router = APIRouter(prefix="/events", tags=["Events"])


@router.get("/", response_model=list[schemas.Event])
def get_all_events(db: Session = Depends(database.get_db)):
    return crud.get_events(db)


@router.get("/{event_id}", response_model=schemas.Event)
def get_single_event(event_id: int, db: Session = Depends(database.get_db)):
    db_event = crud.get_event(db, event_id)
    if not db_event:
        raise HTTPException(status_code=404, detail="Event not found")
    return db_event


@router.post("/", response_model=schemas.Event, dependencies=[Depends(verify_admin)])
def create_event(event: schemas.EventCreate, db: Session = Depends(database.get_db)):
    return crud.create_event(db=db, event=event)


@router.put("/{event_id}", response_model=schemas.Event, dependencies=[Depends(verify_admin)])
def update_event(event_id: int, event: schemas.EventCreate, db: Session = Depends(database.get_db)):
    db_event = crud.get_event(db, event_id)
    if not db_event:
        raise HTTPException(status_code=404, detail="Event not found")

    db_event.title = event.title
    db_event.date = event.date
    db_event.location = event.location
    db_event.quota = event.quota
    db.commit()
    db.refresh(db_event)
    return db_event


@router.delete("/{event_id}", status_code=status.HTTP_204_NO_CONTENT, dependencies=[Depends(verify_admin)])
def delete_event(event_id: int, db: Session = Depends(database.get_db)):
    success = crud.delete_event(db, event_id)
    if not success:
        raise HTTPException(status_code=404, detail="Event not found")
    return {"message": "Event deleted successfully"}
