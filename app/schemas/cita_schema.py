from datetime import date, time
from pydantic import BaseModel

class CitaCreate(BaseModel):
    id_paciente: int
    id_medico: int
    fecha: date
    hora: time
    motivo: str

class CitaOut(CitaCreate):
    id_cita: int
    estado: str
    motivo_cambio: str | None = None

    class Config:
        from_attributes = True