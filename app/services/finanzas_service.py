from fastapi import HTTPException
from sqlalchemy.orm import Session
from app.models.finanzas import ComprobanteVenta, TransaccionCaja, AsientoContable
from app.schemas.finanzas_schema import ComprobanteCreate

class FinanzasService:
    def emitir_comprobante(self, db: Session, datos: ComprobanteCreate) -> ComprobanteVenta:
        if db.query(ComprobanteVenta).filter(ComprobanteVenta.secuencial == datos.secuencial).first():
            raise HTTPException(status_code=409, detail="El secuencial del comprobante ya existe (FIN-01)")

        iva = round(datos.subtotal * (datos.porcentaje_iva / 100), 2)
        total = round(datos.subtotal + iva, 2)

        try:
            comprobante = ComprobanteVenta(
                secuencial=datos.secuencial,
                id_paciente=datos.id_paciente,
                id_cita=datos.id_cita,
                subtotal=datos.subtotal,
                iva=iva,
                total=total,
                forma_pago=datos.forma_pago,
                estado="Emitido",
            )
            db.add(comprobante)
            db.flush()

            transaccion = TransaccionCaja(
                id_comprobante=comprobante.id_comprobante,
                concepto=f"Cobro comprobante {datos.secuencial}",
                tipo="Ingreso",
                valor=total,
            )
            db.add(transaccion)
            db.flush()

            debe = total
            haber = round(datos.subtotal + iva, 2)
            if debe != haber:  # Regla FIN-03
                raise ValueError("Asiento contable descuadrado: debe != haber")

            asiento = AsientoContable(
                id_transaccion=transaccion.id_transaccion,
                descripcion=f"Asiento automático ingreso {datos.secuencial}",
                debe=debe,
                haber=haber,
                es_reverso=False,
            )
            db.add(asiento)
            db.commit()
            db.refresh(comprobante)
            return comprobante
        except Exception as exc:
            db.rollback()
            raise HTTPException(status_code=400, detail=f"Error transaccional al emitir comprobante: {exc}")

    def anular_comprobante(self, db: Session, id_comprobante: int, motivo: str) -> ComprobanteVenta:
        comprobante = db.query(ComprobanteVenta).filter(ComprobanteVenta.id_comprobante == id_comprobante).first()
        if not comprobante:
            raise HTTPException(status_code=404, detail="Comprobante no encontrado")
        if comprobante.estado == "Anulado":
            raise HTTPException(status_code=400, detail="El comprobante ya se encuentra anulado")

        comprobante.estado = "Anulado"
        comprobante.motivo_anulacion = motivo

        reverso_caja = TransaccionCaja(
            id_comprobante=comprobante.id_comprobante,
            concepto=f"Reverso anulación {comprobante.secuencial}: {motivo}",
            tipo="Egreso",
            valor=comprobante.total,
        )
        db.add(reverso_caja)
        db.flush()

        asiento_reverso = AsientoContable(
            id_transaccion=reverso_caja.id_transaccion,
            descripcion=f"Asiento de reverso comprobante {comprobante.secuencial}",
            debe=comprobante.total,
            haber=comprobante.total,
            es_reverso=True,
        )
        db.add(asiento_reverso)
        db.commit()
        db.refresh(comprobante)
        return comprobante