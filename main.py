import pygame, os, sys
from src.jugador import Jugador
from src.gestor_ui import GestorUI
from src.gestor_sonido import GestorSonido
from src.gestor_juego import GestorJuego


def ruta_recursos():
    # directorio base = raíz del proyecto
    return os.path.dirname(os.path.abspath(__file__))

def main():
    pygame.init()
    base = ruta_recursos()
    pantalla = pygame.display.set_mode((960, 540))
    pygame.display.set_caption("CodeShift - Python Demo")

    ui = GestorUI(base, pantalla)
    sonido = GestorSonido(base)
    juego = GestorJuego(base, pantalla, ui, sonido)

    reloj = pygame.time.Clock()
    corriendo = True
    while corriendo:
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                corriendo = False
            else:
                juego.manejar_evento(evento)

        juego.actualizar()
        juego.dibujar()

        pygame.display.flip()
        reloj.tick(60)

    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()
