from app.movimientos.movimiento import MovimientoBanco


class NormalizadorMovimiento:


    @staticmethod
    def normalizar(datos):

        credito = float(
            datos.get(
                "credito",
                0
            ) or 0
        )

        debito = float(
            datos.get(
                "debito",
                0
            ) or 0
        )

        importe = credito - debito

        if importe >= 0:

            tipo = "CREDITO"

        else:

            tipo = "DEBITO"

        return MovimientoBanco(

            fecha=datos.get(
                "fecha",
                ""
            ),

            descripcion=datos.get(
                "descripcion",
                ""
            ).strip(),

            debito=debito,

            credito=credito,

            importe=importe,

            saldo=float(
                datos.get(
                    "saldo",
                    0
                ) or 0
            ),

            tipo=tipo

        )