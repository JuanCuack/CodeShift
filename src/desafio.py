class Desafio:
    def __init__(self, lineas):
        # atributo protegido (lista de líneas)
        self._lineas = lineas

    def obtener_lineas(self):
        return self._lineas


class DesafioMecanografia(Desafio):
    def __init__(self, lineas):
        super().__init__(lineas)

    def cantidad_lineas(self):
        return len(self._lineas)