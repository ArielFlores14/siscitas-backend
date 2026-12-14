from sqlalchemy import Column, Integer, String, Date, Time, ForeignKey
from app.database import Base

class Cita(Base):
    __tablename__ = "cita"

    id_cita = Column(Integer, primary_key=True, index=True)
    id_paciente = Column(Integer, ForeignKey("paciente.id_paciente", ondelete="RESTRICT"), nullable=False)
    id_medico = Column(Integer, nullable=False)
    fecha = Column(Date, nullable=False)
    hora = Column(Time, nullable=False)
    motivo = Column(String(250), nullable=False)
    estado = Column(String(20), default="Pendiente", nullable=False)  # Pendiente, Atendida, Cancelada
    motivo_cambio = Column(String(250), nullable=True)