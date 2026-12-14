from datetime import date
from sqlalchemy import Column, Integer, String, Numeric, Date, Boolean, ForeignKey
from app.database import Base

class ComprobanteVenta(Base):
    __tablename__ = "comprobante_venta"

    id_comprobante = Column(Integer, primary_key=True, index=True)
    secuencial = Column(String(20), unique=True, nullable=False)
    id_paciente = Column(Integer, ForeignKey("paciente.id_paciente", ondelete="RESTRICT"), nullable=False)
    id_cita = Column(Integer, ForeignKey("cita.id_cita", ondelete="RESTRICT"), nullable=True)
    fecha = Column(Date, default=date.today, nullable=False)
    subtotal = Column(Numeric(10, 2), nullable=False)
    iva = Column(Numeric(10, 2), nullable=False)
    total = Column(Numeric(10, 2), nullable=False)
    forma_pago = Column(String(40), nullable=False)
    estado = Column(String(20), default="Emitido", nullable=False)  # Emitido, Anulado
    motivo_anulacion = Column(String(250), nullable=True)

class TransaccionCaja(Base):
    __tablename__ = "transaccion_caja"

    id_transaccion = Column(Integer, primary_key=True, index=True)
    id_comprobante = Column(Integer, ForeignKey("comprobante_venta.id_comprobante", ondelete="RESTRICT"), nullable=True)
    fecha = Column(Date, default=date.today, nullable=False)
    concepto = Column(String(200), nullable=False)
    tipo = Column(String(20), nullable=False)  # Ingreso, Egreso
    valor = Column(Numeric(10, 2), nullable=False)

class AsientoContable(Base):
    __tablename__ = "asiento_contable"

    id_asiento = Column(Integer, primary_key=True, index=True)
    id_transaccion = Column(Integer, ForeignKey("transaccion_caja.id_transaccion", ondelete="RESTRICT"), nullable=False)
    fecha = Column(Date, default=date.today, nullable=False)
    descripcion = Column(String(250), nullable=False)
    debe = Column(Numeric(10, 2), nullable=False)
    haber = Column(Numeric(10, 2), nullable=False)
    es_reverso = Column(Boolean, default=False, nullable=False)