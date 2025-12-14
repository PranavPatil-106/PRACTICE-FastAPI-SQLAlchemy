from sqlalchemy import Column, Integer, String, Float, VARCHAR
from sqlalchemy.ext.declarative import declarative_base

Base= declarative_base()

class Product(Base):
    __tablename__= "product"

    id= Column(Integer, primary_key= True, index= True)
    name= Column(VARCHAR(50))
    description= Column(VARCHAR(150))
    price= Column(Float)
    quantity= Column(Integer)