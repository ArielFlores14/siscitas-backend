from sqlalchemy.orm import Session
from app.models.medico import Medico
from app.schemas.medico_schema import MedicoCreate

class MedicoRepository:
    def find_all_activos(self, db: Session) -> list[Medico]:
        return db.query(Medico).filter(Medico.activo == True).all()

    def find_by_id(self, db: Session, id_medico: int) -> Medico | None:
        return db.query(Medico).filter(Medico.id_medico == id_medico).first()

    def save(self, db: Session, datos: MedicoCreate) -> Medico:
        nuevo = Medico(**datos.model_dump())
        db.add(nuevo)
        db.commit()
        db.refresh(nuevo)
        return nuevo