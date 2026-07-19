class ClasificadorMovimiento:

    REGLAS = [

        ("SIRCREB", "SIRCREB"),

        ("INGRESOS BRUTOS", "ING_BRUTOS"),
        ("IIBB", "ING_BRUTOS"),

        ("LEY 25453", "IMP_25453"),
        ("25.453", "IMP_25453"),

        ("COMISION", "GASTOS_BANCARIOS"),
        ("MANTENIMIENTO", "GASTOS_BANCARIOS"),
        ("GASTOS", "GASTOS_BANCARIOS"),

        ("TRANSFERENCIA", "DEP_TRANSF"),
        ("TRANSFERENCIA RECIBIDA", "DEP_TRANSF"),
        ("DEPOSITO", "DEP_TRANSF"),

    ]

    @classmethod
    def clasificar(cls, movimiento):

        descripcion = movimiento.descripcion.upper()

        for texto, categoria in cls.REGLAS:

            if texto in descripcion:

                movimiento.clasificacion = categoria

                movimiento.procesado = True

                return movimiento

        if movimiento.importe >= 0:

            movimiento.clasificacion = "DEP_TRANSF"

        else:

            movimiento.clasificacion = "PAGOS_EXTRAC"

        movimiento.procesado = True

        return movimiento