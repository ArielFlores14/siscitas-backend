from fastapi import APIRouter, Depends, Header
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas.cita_schema import CitaCreate, CitaOut
from app.schemas.response_rest import ResponseRest
from app.services.cita_service import CitaService

router = APIRouter(prefix="/api/citas", tags=["Citas"])
service = CitaService()

@router.post("/", response_model=ResponseRest[CitaOut], status_code=201)
def agendar_cita(cita: CitaCreate, db: Session = Depends(get_db)):
    return ResponseRest(data=service.agendar(db, cita))

@router.get("/paciente/{cedula}", response_model=ResponseRest[list[CitaOut]])
def consultar_citas_por_cedula(
    cedula: str,
    x_api_token: str = Header(..., description="Token de acceso CIT-07"),
    db: Session = Depends(get_db),
):
    return ResponseRest(data=service.consultar_por_cedula(db, cedula, x_api_token))