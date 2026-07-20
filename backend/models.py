from sqlalchemy import Column, Integer, String

from database import Base


class Appointment(Base):
    __tablename__ = "appointments"

    id = Column(Integer, primary_key=True, index=True)

    name = Column(String, nullable=False)

    phone = Column(String, nullable=False)

    email = Column(String, nullable=False)

    preferred_date = Column(String, nullable=False)

    preferred_time = Column(String, nullable=False)