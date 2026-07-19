import pdfplumber


class LectorPDF:

    @staticmethod
    def leer(ruta_pdf):

        texto = ""

        with pdfplumber.open(ruta_pdf) as pdf:

            for pagina in pdf.pages:

                contenido = pagina.extract_text()

                if contenido:

                    texto += contenido
                    texto += "\n"

        return texto