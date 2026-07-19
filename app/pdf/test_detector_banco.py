from tkinter import Tk
from tkinter.filedialog import askopenfilename

from app.pdf.lector_pdf import LectorPDF
from app.pdf.detector_banco import DetectorBanco


def main():

    Tk().withdraw()

    archivo = askopenfilename(

        title="Seleccione un PDF",

        filetypes=[("PDF", "*.pdf")]

    )

    if not archivo:

        return

    texto = LectorPDF.leer(archivo)

    banco = DetectorBanco.detectar(texto)

    print()

    print("=" * 60)

    print("BANCO DETECTADO")

    print("=" * 60)

    print()

    print(banco)

    print()

    print("=" * 60)


if __name__ == "__main__":

    main()