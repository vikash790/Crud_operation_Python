from sqlalchemy import Column,Integer,String,ForeignKey
from sqlalchemy.orm import relationship
from database import Base

class Laptop(Base):
    __tablename__="laptops"
    id= Column(Integer,primary_key=True,index=True)
    name= Column(String(100),nullable=False)
    price= Column(Integer,nullable=False)

    category_id=Column(Integer, ForeignKey("categories.id"))
    category = relationship(
    "Category",
    back_populates="laptops"
)
