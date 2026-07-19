from tkinter import Tk
from tkinter.filedialog import askopenfilename

from app.pdf.lector_pdf import LectorPDF


def main():

    Tk().withdraw()

    archivo = askopenfilename(

        title="Seleccione un extracto bancario",

        filetypes=[("PDF", "*.pdf")]

    )

    if not archivo:

        print("No se seleccionó ningún PDF.")

        return

    print()

    print("Archivo seleccionado:")

    print(archivo)

    print()

    texto = LectorPDF.leer(archivo)

    print("=" * 80)

    print(texto)

    print("=" * 80)

    print()

    print(f"Caracteres leídos: {len(texto)}")


if __name__ == "__main__":

    main()