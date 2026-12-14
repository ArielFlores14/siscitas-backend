from pydantic import BaseModel

class ConsultaCreate(BaseModel):
    id_cita: int
    antecedentes: str | None = None
    peso: float | None = None
    talla: float | None = None
    presion_arterial: str | None = None
    temperatura: float | None = None
    frecuencia_cardiaca: int | None = None
    codigo_cie10: str
    diagnostico_descripcion: str
    tratamiento: str

class ConsultaOut(ConsultaCreate):
    id_consulta: int
    cerrada: bool

    class Config:
        from_attributes = True

class NotaRectificacionCreate(BaseModel):
    texto_nuevo: str
    usuario: str