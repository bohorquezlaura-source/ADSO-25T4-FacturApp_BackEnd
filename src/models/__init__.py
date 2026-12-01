from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
    'mysql+pymysql://root@localhost:3306/facturapp_25T4?charset=utf8mb4',
    echo=True
)

Session = sessionmaker(bind=engine)

Base = declarative_base()
