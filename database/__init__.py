from database.db import Base, engine
from database.models import Term

def init_db():
    Base.metadata.create_all(bind=engine)