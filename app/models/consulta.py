from datetime import datetime
from sqlalchemy import Column, Integer, String, Numeric, Boolean, DateTime, ForeignKey
from app.database import Base

class Consulta(Base):
    __tablename__ = "consulta"

    id_consulta = Column(Integer, primary_key=True, index=True)
    id_cita = Column(Integer, ForeignKey("cita.id_cita", ondelete="RESTRICT"), unique=True, nullable=False)
    antecedentes = Column(String(500), nullable=True)
    peso = Column(Numeric(5, 2), nullable=True)
    talla = Column(Numeric(5, 2), nullable=True)
    presion_arterial = Column(String(20), nullable=True)
    temperatura = Column(Numeric(4, 2), nullable=True)
    frecuencia_cardiaca = Column(Integer, nullable=True)
    codigo_cie10 = Column(String(20), nullable=False)
    diagnostico_descripcion = Column(String(300), nullable=False)
    tratamiento = Column(String(500), nullable=False)
    cerrada = Column(Boolean, default=False, nullable=False)

class NotaRectificacion(Base):
    __tablename__ = "nota_rectificacion"

    id_nota = Column(Integer, primary_key=True, index=True)
    id_consulta = Column(Integer, ForeignKey("consulta.id_consulta", ondelete="RESTRICT"), nullable=False)
    texto_original = Column(String(500), nullable=False)
    texto_nuevo = Column(String(500), nullable=False)
    usuario = Column(String(80), nullable=False)
    fecha = Column(DateTime, default=datetime.utcnow, nullable=False)