from sqlmodel import SQLModel


class Room(SQLModel, table=True):  # type: ignore[call-arg]
    __tablename__: str = "rooms"
    
