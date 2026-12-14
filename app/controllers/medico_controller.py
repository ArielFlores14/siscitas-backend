from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas.medico_schema import MedicoCreate, MedicoOut
from app.schemas.response_rest import ResponseRest
from app.services.medico_service import MedicoService

router = APIRouter(prefix="/api/medicos", tags=["Colaboradores - Médicos"])
service = MedicoService()

@router.get("/", response_model=ResponseRest[list[MedicoOut]])
def listar_medicos(db: Session = Depends(get_db)):
    return ResponseRest(data=service.listar_activos(db))

@router.post("/", response_model=ResponseRest[MedicoOut], status_code=201)
def registrar_medico(medico: MedicoCreate, db: Session = Depends(get_db)):
    return ResponseRest(data=service.crear(db, medico))