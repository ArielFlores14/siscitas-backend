from datetime import date, time
from sqlalchemy.orm import Session
from app.models.cita import Cita
from app.schemas.cita_schema import CitaCreate

class CitaRepository:
    def existe_franja_ocupada(self, db: Session, id_medico: int, fecha: date, hora: time) -> bool:
        return (
            db.query(Cita)
            .filter(
                Cita.id_medico == id_medico,
                Cita.fecha == fecha,
                Cita.hora == hora,
                Cita.estado != "Cancelada",
            )
            .first()
            is not None
        )

    def find_by_paciente_id(self, db: Session, id_paciente: int) -> list[Cita]:
        return db.query(Cita).filter(Cita.id_paciente == id_paciente).all()

    def save(self, db: Session, datos: CitaCreate) -> Cita:
        nueva = Cita(**datos.model_dump(), estado="Pendiente")
        db.add(nueva)
        db.commit()
        db.refresh(nueva)
        return nueva