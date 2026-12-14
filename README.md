# SisCitas Backend — Grupo 05

Implementación del backend para el sistema de gestión de citas médicas **SisCitas**, desarrollado en **FastAPI + PostgreSQL** siguiendo una arquitectura por capas (`models`, `schemas`, `repositories`, `services`, `controllers`) trazable a la SRS (T02.01) y SDD (T02.02).

## Integrantes y distribución de tareas
- **Ariel Flores:** Arquitectura base, configuración de base de datos, módulo de Pacientes (validación de cédula PAC-01), módulo de Citas (control de cruces CIT-02) y API REST por cédula con token (CIT-07).
- **Alex Tuquerrez:** Módulo de Colaboradores y Médicos (COL-01, COL-03) y documentación OpenAPI/Swagger.
- **Wenceslao Martinez:** Módulo de Consultas Médicas (estado Atendida CIT-04 y notas de rectificación CON-04) e Ingresos, Egresos y Contabilidad (comprobantes, asientos balanceados FIN-03 y anulaciones con reverso FIN-04).

## Instalación y ejecución
1. Crear base de datos `siscitas` en PostgreSQL.
2. Activar entorno virtual: `.\venv\Scripts\activate`
3. Instalar dependencias: `pip install fastapi uvicorn sqlalchemy "psycopg[binary]" pydantic`
4. Ejecutar servidor: `python -m uvicorn app.main:app --reload`
5. Abrir Swagger UI en `http://127.0.0.1:8000/docs`
