from sqlalchemy.orm import Session
from app.models.paciente import Paciente
from app.schemas.paciente_schema import PacienteCreate

class PacienteRepository:
    def find_all(self, db: Session) -> list[Paciente]:
        return db.query(Paciente).filter(Paciente.activo == True).all()

    def find_by_identificacion(self, db: Session, identificacion: str) -> Paciente | None:
        return db.query(Paciente).filter(Paciente.identificacion == identificacion).first()

    def save(self, db: Session, datos: PacienteCreate) -> Paciente:
        nuevo = Paciente(**datos.model_dump())
        db.add(nuevo)
        db.commit()
        db.refresh(nuevo)
        return nuevo