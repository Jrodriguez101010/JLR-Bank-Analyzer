from app.movimientos.normalizador import NormalizadorMovimiento
from app.movimientos.clasificador import ClasificadorMovimiento


movimientos = [

    {
        "fecha": "01/07/2026",
        "descripcion": "TRANSFERENCIA RECIBIDA",
        "credito": 100000,
        "debito": 0,
        "saldo": 300000
    },

    {
        "fecha": "02/07/2026",
        "descripcion": "COMISION MANTENIMIENTO",
        "credito": 0,
        "debito": 5000,
        "saldo": 295000
    },

    {
        "fecha": "03/07/2026",
        "descripcion": "RETENCION SIRCREB",
        "credito": 0,
        "debito": 3000,
        "saldo": 292000
    }

]

for datos in movimientos:

    movimiento = NormalizadorMovimiento.normalizar(datos)

    movimiento = ClasificadorMovimiento.clasificar(movimiento)

    print(
        movimiento.descripcion,
        "->",
        movimiento.clasificacion
    )