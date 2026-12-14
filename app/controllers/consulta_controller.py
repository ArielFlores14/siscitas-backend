from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas.consulta_schema import ConsultaCreate, ConsultaOut, NotaRectificacionCreate
from app.schemas.response_rest import ResponseRest
from app.services.consulta_service import ConsultaService

router = APIRouter(prefix="/api/consultas", tags=["Consultas Médicas"])
service = ConsultaService()

@router.post("/", response_model=ResponseRest[ConsultaOut], status_code=201)
def guardar_consulta(consulta: ConsultaCreate, db: Session = Depends(get_db)):
    return ResponseRest(data=service.registrar_consulta(db, consulta))

@router.patch("/{id_consulta}/cerrar", response_model=ResponseRest[ConsultaOut])
def cerrar_consulta(id_consulta: int, db: Session = Depends(get_db)):
    return ResponseRest(data=service.cerrar(db, id_consulta))

@router.post("/{id_consulta}/rectificaciones", status_code=201)
def agregar_nota_rectificacion(id_consulta: int, nota: NotaRectificacionCreate, db: Session = Depends(get_db)):
    return ResponseRest(data=service.rectificar(db, id_consulta, nota))