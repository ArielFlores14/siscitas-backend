from sqlalchemy.orm import Session
from app.repositories.medico_repository import MedicoRepository
from app.schemas.medico_schema import MedicoCreate

class MedicoService:
    def __init__(self):
        self.repo = MedicoRepository()

    def listar_activos(self, db: Session):
        return self.repo.find_all_activos(db)

    def crear(self, db: Session, datos: MedicoCreate):
        return self.repo.save(db, datos)