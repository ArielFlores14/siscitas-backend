from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas.paciente_schema import PacienteCreate, PacienteOut
from app.schemas.response_rest import ResponseRest
from app.services.paciente_service import PacienteService

router = APIRouter(prefix="/api/pacientes", tags=["Pacientes"])
service = PacienteService()

@router.get("/", response_model=ResponseRest[list[PacienteOut]])
def consultar_pacientes(db: Session = Depends(get_db)):
    return ResponseRest(data=service.listar(db))

@router.post("/", response_model=ResponseRest[PacienteOut], status_code=201)
def crear_paciente(paciente: PacienteCreate, db: Session = Depends(get_db)):
    return ResponseRest(data=service.crear(db, paciente))