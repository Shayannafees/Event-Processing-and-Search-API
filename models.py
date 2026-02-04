from sqlalchemy import Column, Integer, String
from database import Base

class EventDB(Base):        #defines a table in DB 
    __tablename__ = "events"        #the table name will be "events"

    #columns
    id = Column(Integer, primary_key=True, index=True)  #unique primary key,(autoincremented int)
    timestamp = Column(Integer, index=True)     #int, indexed for faster queries
    data = Column(String)       #str to store event info


    

    

