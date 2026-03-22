import pygame, time, os, json
from src.desafio import DesafioMecanografia
from src.jugador import Jugador

class GestorJuego:
    def __init__(self, base_dir, pantalla, ui, sonido):
        self.base = base_dir
        self.pantalla = pantalla
        self.ui = ui
        self.sonido = sonido
        self.jugador = Jugador("Empleado")

        # estados: menú, instrucciones, jugando, resultados
        self.estado = "menu"

        # niveles (líneas a escribir)
        self.niveles = [
            DesafioMecanografia(["print('Hola Mundo')"]),
            DesafioMecanografia(["suma = 2 + 3", "print(suma)"]),
            DesafioMecanografia(["for i in range(3):", "    print(i)"])
        ]

        self.nivel_actual = 0
        self.indice_linea = 0
        self.entrada_usuario = ""
        self.inicio_linea = None

        self.archivo_puntajes = os.path.join(self.base, "data", "scores.json")

    def iniciar_nivel(self, numero):
        self.nivel_actual = numero
        self.indice_linea = 0
        self.entrada_usuario = ""
        self.jugador.reiniciar()
        self.inicio_linea = time.time()

    def manejar_evento_menu(self, evento):
        if evento.type == pygame.KEYDOWN and evento.key == pygame.K_RETURN:
            self.estado = "instrucciones"

    def manejar_evento_instrucciones(self, evento):
        if evento.type == pygame.KEYDOWN and evento.key == pygame.K_RETURN:
            self.estado = "jugando"
            self.iniciar_nivel(0)

    def manejar_evento_jugando(self, evento):
        if evento.type == pygame.KEYDOWN:
            if evento.key == pygame.K_BACKSPACE:
                self.entrada_usuario = self.entrada_usuario[:-1]

            elif evento.key == pygame.K_RETURN:
                self.validar_linea(final=True)

            else:
                ch = evento.unicode
                if ch != "":
                    linea_objetivo = self.obtener_linea_actual()
                    pos = len(self.entrada_usuario)
                    esperado = linea_objetivo[pos] if pos < len(linea_objetivo) else None

                    self.entrada_usuario += ch
                    self.sonido.reproducir_tecla()

                    if esperado is None or ch != esperado:
                        self.jugador.agregar_error()
                        self.sonido.reproducir_error()
                    else:
                        self.jugador.aumentar_multiplicador(0.1)
                        self.jugador.agregar_puntos(1, speed_bonus=1.0)

                    if self.entrada_usuario == linea_objetivo:
                        self.validar_linea(final=False)

    def validar_linea(self, final=False):
        ahora = time.time()
        if self.inicio_linea is None:
            self.inicio_linea = ahora

        tiempo = ahora - self.inicio_linea
        puntos_base = 50 * (1 if final else 0)
        bonus_velocidad = max(0.5, 3.0 - tiempo)

        linea = self.obtener_linea_actual()

        if self.entrada_usuario == linea:
            self.jugador.agregar_puntos(puntos_base, speed_bonus=bonus_velocidad)
        else:
            self.jugador.agregar_error()
            self.sonido.reproducir_error()

        self.indice_linea += 1
        self.entrada_usuario = ""
        self.inicio_linea = time.time()

        nivel = self.niveles[self.nivel_actual]

        if self.indice_linea >= nivel.cantidad_lineas():
            if self.nivel_actual + 1 < len(self.niveles):
                self.nivel_actual += 1
                self.indice_linea = 0
            else:
                self.estado = "resultados"
                self.guardar_puntaje()

    def obtener_linea_actual(self):
        nivel = self.niveles[self.nivel_actual]
        lineas = nivel.obtener_lineas()
        if self.indice_linea < len(lineas):
            return lineas[self.indice_linea]
        return ""

    def guardar_puntaje(self):
        data = {
            "nombre": self.jugador.obtener_nombre(),
            "puntaje": int(self.jugador.obtener_puntaje()),
            "errores": self.jugador.obtener_errores()
        }
        try:
            if os.path.exists(self.archivo_puntajes):
                with open(self.archivo_puntajes, "r", encoding="utf-8") as f:
                    existente = json.load(f)
            else:
                existente = {"scores": []}

            existente["scores"].append(data)

            with open(self.archivo_puntajes, "w", encoding="utf-8") as f:
                json.dump(existente, f, indent=2, ensure_ascii=False)

        except Exception as e:
            print("Error guardando puntaje:", e)

    def manejar_evento_resultados(self, evento):
        if evento.type == pygame.KEYDOWN and evento.key == pygame.K_RETURN:
            self.estado = "menu"

    def manejar_evento(self, evento):
        if self.estado == "menu":
            self.manejar_evento_menu(evento)
        elif self.estado == "instrucciones":
            self.manejar_evento_instrucciones(evento)
        elif self.estado == "jugando":
            self.manejar_evento_jugando(evento)
        elif self.estado == "resultados":
            self.manejar_evento_resultados(evento)

    def actualizar(self):
        pass

    def dibujar(self):
        if self.estado == "menu":
            self.ui.dibujar_inicio()

        elif self.estado == "instrucciones":
            self.ui.dibujar_instrucciones()

        elif self.estado == "jugando":
            self.ui.dibujar_fondo_juego()
            w, h = self.pantalla.get_size()

            linea = self.obtener_linea_actual()
            objetivo = self.ui.fuente.render(linea, True, (20,20,20))
            self.pantalla.blit(objetivo, (w//2 - objetivo.get_width()//2, 120))

            usuario = self.ui.fuente_grande.render(self.entrada_usuario, True, (10,200,10))
            self.pantalla.blit(usuario, (w//2 - usuario.get_width()//2, 240))

            hud = f"Puntaje: {int(self.jugador.obtener_puntaje())}  Multiplicador: x{self.jugador.obtener_multiplicador():.2f}  Errores: {self.jugador.obtener_errores()}"
            hud_surf = self.ui.fuente.render(hud, True, (240,240,200))
            self.pantalla.blit(hud_surf, (20, 20))

        elif self.estado == "resultados":
            self.ui.dibujar_pantalla_puntaje(self.jugador.obtener_puntaje(), self.jugador.obtener_errores())