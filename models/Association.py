from database import Base 
from sqlalchemy import Column , Integer , String , ForeignKey
from sqlalchemy.orm import relationship

class AssociationModel(Base):
    __tablename__ = "package_truck"
    id = Column(Integer,primary_key=True)
    package_id  = Column(Integer,ForeignKey("package.id"))
    truck_id = Column(Integer,ForeignKey("truck.id"))
    
   