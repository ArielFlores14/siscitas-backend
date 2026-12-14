from fastapi import HTTPException
from sqlalchemy.orm import Session
from app.repositories.cita_repository import CitaRepository
from app.repositories.paciente_repository import PacienteRepository
from app.schemas.cita_schema import CitaCreate

API_TOKEN_VALIDO = "siscitas-token-2026"

class CitaService:
    def __init__(self):
        self.cita_repo = CitaRepository()
        self.paciente_repo = PacienteRepository()

    def agendar(self, db: Session, datos: CitaCreate):
        if self.cita_repo.existe_franja_ocupada(db, datos.id_medico, datos.fecha, datos.hora):
            raise HTTPException(status_code=409, detail="Franja horaria no disponible para este médico (CIT-02)")
        return self.cita_repo.save(db, datos)

    def consultar_por_cedula(self, db: Session, cedula: str, token: str):
        if token != API_TOKEN_VALIDO:
            raise HTTPException(status_code=401, detail="Token inválido o no autorizado (CIT-07)")
        paciente = self.paciente_repo.find_by_identificacion(db, cedula)
        if not paciente:
            raise HTTPException(status_code=404, detail="Paciente no encontrado con la cédula ingresada")
        return self.cita_repo.find_by_paciente_id(db, paciente.id_paciente)