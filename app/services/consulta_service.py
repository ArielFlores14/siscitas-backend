from fastapi import HTTPException
from sqlalchemy.orm import Session
from app.models.cita import Cita
from app.repositories.consulta_repository import ConsultaRepository
from app.schemas.consulta_schema import ConsultaCreate, NotaRectificacionCreate

class ConsultaService:
    def __init__(self):
        self.repo = ConsultaRepository()

    def registrar_consulta(self, db: Session, datos: ConsultaCreate):
        cita = db.query(Cita).filter(Cita.id_cita == datos.id_cita).first()
        if not cita:
            raise HTTPException(status_code=404, detail="La cita indicada no existe")
        if cita.estado != "Pendiente":
            raise HTTPException(status_code=400, detail="Solo se pueden atender citas en estado Pendiente")
        return self.repo.save_y_marcar_atendida(db, datos, cita)

    def cerrar(self, db: Session, id_consulta: int):
        consulta = self.repo.find_by_id(db, id_consulta)
        if not consulta:
            raise HTTPException(status_code=404, detail="Consulta no encontrada")
        return self.repo.cerrar_consulta(db, consulta)

    def rectificar(self, db: Session, id_consulta: int, datos: NotaRectificacionCreate):
        consulta = self.repo.find_by_id(db, id_consulta)
        if not consulta:
            raise HTTPException(status_code=404, detail="Consulta no encontrada")
        if not consulta.cerrada:
            raise HTTPException(status_code=400, detail="La consulta aún está abierta; edítela directamente antes de cerrarla (CON-04)")
        return self.repo.agregar_rectificacion(db, consulta, datos.texto_nuevo, datos.usuario)