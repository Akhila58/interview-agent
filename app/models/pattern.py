from sqlalchemy import Column, Integer, String
from app.database import Base


class Pattern(Base):
    __tablename__ = "patterns"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False, unique=True)
    sequence_number = Column(Integer, nullable=False)