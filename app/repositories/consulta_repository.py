from sqlalchemy.orm import Session
from app.models.consulta import Consulta, NotaRectificacion
from app.models.cita import Cita
from app.schemas.consulta_schema import ConsultaCreate

class ConsultaRepository:
    def find_by_id(self, db: Session, id_consulta: int) -> Consulta | None:
        return db.query(Consulta).filter(Consulta.id_consulta == id_consulta).first()

    def save_y_marcar_atendida(self, db: Session, datos: ConsultaCreate, cita: Cita) -> Consulta:
        consulta = Consulta(**datos.model_dump(), cerrada=False)
        cita.estado = "Atendida"  # Regla CIT-04
        db.add(consulta)
        db.commit()
        db.refresh(consulta)
        return consulta

    def cerrar_consulta(self, db: Session, consulta: Consulta) -> Consulta:
        consulta.cerrada = True
        db.commit()
        db.refresh(consulta)
        return consulta

    def agregar_rectificacion(self, db: Session, consulta: Consulta, texto_nuevo: str, usuario: str) -> NotaRectificacion:
        nota = NotaRectificacion(
            id_consulta=consulta.id_consulta,
            texto_original=consulta.tratamiento,
            texto_nuevo=texto_nuevo,
            usuario=usuario,
        )
        db.add(nota)
        db.commit()
        db.refresh(nota)
        return nota