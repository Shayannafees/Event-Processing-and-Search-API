from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker


# SQLALCHEMY_DATABASE_URL = "sqlite:///./events.db"

# engine = create_engine(
#     SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False}
# )

# SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Base = declarative_base()

SQLALCHEMY_DATABASE_URL = "sqlite:///./events.db"    #sqlalchemy_data.... is a connection link to DB   &    #sqlite:///./ is a local SQLite file called events.db

engine = create_engine(                 #engine is the bridge between python and database
    SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False}      #check_same_thread=False is used to access multiple threads safely from DB
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
#sessionlocal is factory for creating DB sessions
#session is as workplace where we can query data, add/delete/update rows and commit changes
#autocommit=False is to call DB explicitly e.g: db.commit()
#autoflush=False => changes aren't automatically flushed to DB until we commit


Base = declarative_base()
#Base is parent class for all DB models
#any table created will inherit from Base
#this is how SQLAlchemy knows what table exist and their structure

