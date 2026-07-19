from dataclasses import dataclass


@dataclass
class ResumenBancario:

    empresa: str = ""

    banco: str = ""

    cuenta: str = ""

    periodo: str = ""

    saldo_inicial: float = 0.0

    depositos: float = 0.0

    vencimiento_plazo_fijo: float = 0.0

    retiros_cuentas_propias: float = 0.0

    constitucion_plazo_fijo: float = 0.0

    extracciones: float = 0.0

    gastos_bancarios: float = 0.0

    iva: float = 0.0

    rg_2408: float = 0.0

    percepciones_iibb: float = 0.0

    sircreb: float = 0.0

    impuesto_debito: float = 0.0

    impuesto_credito: float = 0.0

    saldo_final: float = 0.0