from sqlalchemy import Column, Integer, String, Date, Boolean
from app.database import Base

class Paciente(Base):
    __tablename__ = "paciente"

    id_paciente = Column(Integer, primary_key=True, index=True)
    identificacion = Column(String(13), unique=True, nullable=False, index=True)
    apellidos = Column(String(100), nullable=False)
    nombres = Column(String(100), nullable=False)
    fecha_nacimiento = Column(Date, nullable=False)
    sexo = Column(String(20), nullable=False)
    telefono = Column(String(20), nullable=False)
    correo = Column(String(120), nullable=True)
    direccion = Column(String(200), nullable=True)
    activo = Column(Boolean, default=True, nullable=False)