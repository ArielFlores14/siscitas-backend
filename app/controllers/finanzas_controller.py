from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas.finanzas_schema import ComprobanteCreate, ComprobanteOut, AnulacionRequest
from app.schemas.response_rest import ResponseRest
from app.services.finanzas_service import FinanzasService

router = APIRouter(prefix="/api/finanzas", tags=["Ingresos, Egresos y Contabilidad"])
service = FinanzasService()

@router.post("/comprobantes", response_model=ResponseRest[ComprobanteOut], status_code=201)
def emitir_comprobante(datos: ComprobanteCreate, db: Session = Depends(get_db)):
    return ResponseRest(data=service.emitir_comprobante(db, datos))

@router.patch("/comprobantes/{id_comprobante}/anular", response_model=ResponseRest[ComprobanteOut])
def anular_comprobante(id_comprobante: int, body: AnulacionRequest, db: Session = Depends(get_db)):
    return ResponseRest(data=service.anular_comprobante(db, id_comprobante, body.motivo))