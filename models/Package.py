from database import Base 
from sqlalchemy import Column , Integer , String , Float , ForeignKey
from sqlalchemy.orm import relationship

class PackageModel(Base):
    __tablename__ = "package"
    id = Column(Integer,primary_key=True)
    package_code = Column(String(50),nullable=False,unique=True)
    weight = Column(Float,nullable=False)
    warehouse_id = Column(Integer,ForeignKey("warehouse.id"),nullable=False)

    warehouse = relationship("WarehouseModel",back_populates="packages")
    
    waybill = relationship("WayBillModel",back_populates="package")

    trucks = relationship("PackageModel",secondary="Association",back_populates="packages")