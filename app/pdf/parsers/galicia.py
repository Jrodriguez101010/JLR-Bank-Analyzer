class ParserGalicia:

    @staticmethod
    def obtener_lineas(texto):

        lineas = []

        for linea in texto.splitlines():

            linea = linea.strip()

            if not linea:
                continue

            lineas.append(linea)

        return lineas