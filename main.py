from models import EventDB
from database import engine, Base, SessionLocal
from fastapi import Depends, FastAPI, Query
from pydantic import BaseModel
from sqlalchemy.orm import Session



app = FastAPI()

#schema for incoming requests
class Event(BaseModel):
    timestamp: int
    data: str

#dependency to get DB session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


#create tables, (run once)
Base.metadata.create_all(bind=engine)   #looks all models that inherit from Base(like eventDB)


@app.get("/")
def root():
    return {"message": "shayan is running"}



#post endpoint
@app.post("/events")
def add_event(event: Event, db: Session = Depends(get_db)):
    db_event = EventDB(timestamp=event.timestamp, data=event.data)  #python object representing new row
    db.add(db_event) #stage it to be added to DB
    db.commit() #write it to DB
    db.refresh(db_event)    #reload object with updated info from DB
    return {"message": "Event added successfully", "id": db_event.id}   #return JSON with ID 


#getting events
@app.get("/events")
def get_events(
    start: int = Query(..., description= "Start timestamp"),
    end: int = Query(..., description="End timestamp"),
    db: Session = Depends(get_db)
):
    events = db.query(EventDB).filter(EventDB.timestamp >= start, EventDB.timestamp <= end).all()
    return {"events": [{"id": e.id, "timestamp": e.timestamp, "data": e.data} for e in events]}






