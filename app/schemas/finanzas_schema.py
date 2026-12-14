from datetime import date
from pydantic import BaseModel

class ComprobanteCreate(BaseModel):
    secuencial: str
    id_paciente: int
    id_cita: int | None = None
    subtotal: float
    porcentaje_iva: float = 15.0
    forma_pago: str

class ComprobanteOut(BaseModel):
    id_comprobante: int
    secuencial: str
    id_paciente: int
    fecha: date
    subtotal: float
    iva: float
    total: float
    forma_pago: str
    estado: str

    class Config:
        from_attributes = True

class AnulacionRequest(BaseModel):
    motivo: str