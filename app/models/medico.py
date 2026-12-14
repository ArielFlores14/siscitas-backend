from sqlalchemy import Column, Integer, String, Boolean
from app.database import Base

class Medico(Base):
    __tablename__ = "medico"

    id_medico = Column(Integer, primary_key=True, index=True)
    identificacion = Column(String(13), unique=True, nullable=False)
    nombres = Column(String(100), nullable=False)
    apellidos = Column(String(100), nullable=False)
    especialidad = Column(String(100), nullable=False)
    registro_profesional = Column(String(50), unique=True, nullable=False)
    telefono = Column(String(20), nullable=False)
    correo = Column(String(120), nullable=False)
    activo = Column(Boolean, default=True, nullable=False)