from dataclasses import dataclass


@dataclass
class MovimientoBanco:

    fecha: str

    descripcion: str

    debito: float = 0.0

    credito: float = 0.0

    importe: float = 0.0

    saldo: float = 0.0

    tipo: str = ""

    clasificacion: str = ""

    observaciones: str = ""

    banco: str = ""

    cuenta: str = ""

    procesado: bool = False