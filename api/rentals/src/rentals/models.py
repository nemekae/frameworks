from sqlmodel import SQLModel

class Room(SQLModel, table=True):
    __tablename__: str = "rooms"
    
