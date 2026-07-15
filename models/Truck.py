from database import Base 
from sqlalchemy import Column , Integer , String , ForeignKey
from sqlalchemy.orm import relationship

class TruckModel(Base):
    __tablename__ = "truck"
    id = Column(Integer,primary_key=True)
    license_plate = Column(String(50),nullable=False)
    
    packages = relationship("TruckModel",secondary="Association",back_populates="trucks")
