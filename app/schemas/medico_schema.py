from pydantic import BaseModel

class MedicoCreate(BaseModel):
    identificacion: str
    nombres: str
    apellidos: str
    especialidad: str
    registro_profesional: str
    telefono: str
    correo: str

class MedicoOut(MedicoCreate):
    id_medico: int
    activo: bool

    class Config:
        from_attributes = True