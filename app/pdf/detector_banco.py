class DetectorBanco:

    BANCOS = {

        "GALICIA": [
            "BANCO GALICIA",
            "GALICIA"
        ],

        "SANTANDER": [
            "SANTANDER"
        ],

        "BBVA": [
            "BBVA",
            "BANCO BBVA"
        ],

        "MACRO": [
            "BANCO MACRO",
            "MACRO"
        ],

        "NACION": [
            "BANCO DE LA NACION",
            "BANCO NACION"
        ]
    }


    @classmethod
    def detectar(cls, texto):

        texto = texto.upper()

        for banco, palabras in cls.BANCOS.items():

            for palabra in palabras:

                if palabra in texto:

                    return banco

        return "DESCONOCIDO"