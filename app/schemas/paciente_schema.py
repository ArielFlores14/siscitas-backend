from datetime import date
from pydantic import BaseModel, Field

class PacienteCreate(BaseModel):
    identificacion: str = Field(..., min_length=10, max_length=13)
    apellidos: str
    nombres: str
    fecha_nacimiento: date
    sexo: str
    telefono: str
    correo: str | None = None
    direccion: str | None = None

class PacienteOut(PacienteCreate):
    id_paciente: int
    activo: bool

    class Config:
        from_attributes = True