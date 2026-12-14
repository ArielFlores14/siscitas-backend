from fastapi import HTTPException
from sqlalchemy.orm import Session
from app.repositories.paciente_repository import PacienteRepository
from app.schemas.paciente_schema import PacienteCreate

def validar_cedula_ecuador(cedula: str) -> bool:
    if len(cedula) != 10 or not cedula.isdigit():
        return False
    provincia = int(cedula[:2])
    if provincia < 1 or provincia > 24:
        return False
    coeficientes = [2, 1, 2, 1, 2, 1, 2, 1, 2]
    suma = 0
    for i in range(9):
        val = int(cedula[i]) * coeficientes[i]
        suma += val - 9 if val >= 10 else val
    verificador = (10 - (suma % 10)) % 10
    return verificador == int(cedula[9])

class PacienteService:
    def __init__(self):
        self.repo = PacienteRepository()

    def listar(self, db: Session):
        return self.repo.find_all(db)

    def crear(self, db: Session, datos: PacienteCreate):
        if len(datos.identificacion) == 10 and not validar_cedula_ecuador(datos.identificacion):
            raise HTTPException(status_code=400, detail="Cédula ecuatoriana inválida (PAC-01)")
        if self.repo.find_by_identificacion(db, datos.identificacion):
            raise HTTPException(status_code=409, detail="Ya existe un paciente con esa identificación")
        return self.repo.save(db, datos)