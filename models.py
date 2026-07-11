from sqlalchemy import Column, Integer, String
from database import Base

class Teams(Base):
    __tablename__ = "teams"

    id = Column(Integer, primary_key=True)
    country_name = Column(String(50), nullable=False)
    coach_name = Column(String(50), nullable=False)
    group_name = Column(String(50), nullable=False)
    points = Column(Integer, nullable=False)