from fastapi import FastAPI
from app.database import Base, engine
from app.models import paciente, cita, medico, consulta, finanzas  # noqa: F401
from app.controllers import (
    paciente_controller,
    cita_controller,
    medico_controller,
    consulta_controller,
    finanzas_controller,
)

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="SisCitas API - Grupo 05",
    description="Backend en capas para gestión de citas médicas (UPS - Ingeniería de Software)",
    version="1.0.0",
)

app.include_router(paciente_controller.router)
app.include_router(medico_controller.router)
app.include_router(cita_controller.router)
app.include_router(consulta_controller.router)
app.include_router(finanzas_controller.router)