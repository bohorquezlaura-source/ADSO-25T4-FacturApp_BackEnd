from flask import Flask

from src.models import Base, engine
from src.models.categories import Category  

def create_app():
    app = Flask(__name__)

    print("Modelos registrados:", Base.metadata.tables.keys())

    try:
        Base.metadata.create_all(bind=engine)
        print("Tablas creadas correctamente")
    except Exception as e:
        print("Error creando tablas:", e)

    return app
