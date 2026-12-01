from sqlalchemy import Column, Integer, String
from src.models import Base

class Category(Base):
    __tablename__ = 'categories'

    id = Column(Integer, primary_key=True)
    name = Column(String(255), nullable=False)
    description = Column(String(255), nullable=True)

    def __init__(self, name, description=None):
        self.name = name
        self.description = description
        
    
