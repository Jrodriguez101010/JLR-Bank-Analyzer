from app.movimientos.normalizador import NormalizadorMovimiento


movimiento = {

    "fecha": "01/07/2026",

    "descripcion": "TRANSFERENCIA RECIBIDA",

    "credito": 150000,

    "debito": 0,

    "saldo": 450000

}

resultado = NormalizadorMovimiento.normalizar(
    movimiento
)

print(resultado)