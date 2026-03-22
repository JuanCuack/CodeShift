class Jugador:
    def __init__(self, nombre="Empleado"):
        self.__nombre = nombre
        self.__puntaje = 0.0
        self.__multiplicador = 1.0
        self.__errores = 0
        self.__ultimo_tiempo = None

    def obtener_nombre(self):
        return self.__nombre

    def obtener_puntaje(self):
        return self.__puntaje

    def obtener_multiplicador(self):
        return self.__multiplicador

    def obtener_errores(self):
        return self.__errores

    def establecer_nombre(self, nombre):
        self.__nombre = nombre

    def establecer_puntaje(self, val):
        self.__puntaje = float(val)

    def establecer_multiplicador(self, val):
        self.__multiplicador = float(val)

    def establecer_errores(self, val):
        self.__errores = int(val)

    def agregar_puntos(self, base, speed_bonus=1.0):
        self.__puntaje += base * self.__multiplicador * speed_bonus

    def agregar_error(self):
        self.__errores += 1
        self.__multiplicador = max(1.0, self.__multiplicador - 0.25)

    def aumentar_multiplicador(self, val=0.5):
        self.__multiplicador += val

    def reiniciar(self):
        self.__puntaje = 0.0
        self.__multiplicador = 1.0
        self.__errores = 0
        self.__ultimo_tiempo = None
