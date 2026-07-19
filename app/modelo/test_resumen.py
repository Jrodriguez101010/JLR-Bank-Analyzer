from app.modelo.resumen_bancario import ResumenBancario


resumen = ResumenBancario()

resumen.empresa = "Estudio José Luis Rodriguez"

resumen.banco = "GALICIA"

resumen.periodo = "07/2026"

resumen.depositos = 150000

resumen.gastos_bancarios = 5000

resumen.sircreb = 3000

print(resumen)