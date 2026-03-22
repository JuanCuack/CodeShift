import pygame, os

class GestorUI:
    def __init__(self, base_dir, pantalla):
        self.base = base_dir
        self.pantalla = pantalla

        pygame.font.init()

        # Cargar fuente
        font_path = os.path.join(self.base, "assets", "fonts", "PressStart2P.ttf")

        if os.path.exists(font_path) and os.path.getsize(font_path) > 10:
            try:
                self.fuente = pygame.font.Font(font_path, 22)
                self.fuente_grande = pygame.font.Font(font_path, 28)
            except:
                self.fuente = pygame.font.SysFont("Consolas", 22)
                self.fuente_grande = pygame.font.SysFont("Consolas", 28)
        else:
            self.fuente = pygame.font.SysFont("Consolas", 22)
            self.fuente_grande = pygame.font.SysFont("Consolas", 28)

        # Cargar imágenes
        self.imagenes = {}

        rutas = {
            "inicio": "start.png",
            "instrucciones": "instructions.png",
            "juego": "gameplay.png",
            "puntaje": "score.png"
        }

        for clave, archivo in rutas.items():
            path = os.path.join(self.base, "assets", "images", archivo)
            if os.path.exists(path):
                self.imagenes[clave] = pygame.image.load(path).convert()

    # --------------------
    # DIBUJADO DE PANTALLAS
    # --------------------

    def dibujar_inicio(self):
        img = self.imagenes.get("inicio")
        if img:
            self.pantalla.blit(pygame.transform.scale(img, self.pantalla.get_size()), (0,0))

        texto = ""
        r = self.fuente.render(texto, True, (240,240,200))
        self.pantalla.blit(r, (40, self.pantalla.get_height() - 80))

    def dibujar_instrucciones(self):
        img = self.imagenes.get("instrucciones")
        if img:
            self.pantalla.blit(pygame.transform.scale(img, self.pantalla.get_size()), (0,0))

    def dibujar_fondo_juego(self):
        img = self.imagenes.get("juego")
        if img:
            self.pantalla.blit(pygame.transform.scale(img, self.pantalla.get_size()), (0,0))

    def dibujar_pantalla_puntaje(self, puntaje, errores):
        img = self.imagenes.get("puntaje")
        if img:
            self.pantalla.blit(pygame.transform.scale(img, self.pantalla.get_size()), (0,0))

        w, h = self.pantalla.get_size()

        texto_puntaje = self.fuente_grande.render(str(int(puntaje)), True, (70,30,10))
        self.pantalla.blit(texto_puntaje, (w//2 - texto_puntaje.get_width()//2, h//2 - 50))

        texto_errores = self.fuente.render(f"Errores: {errores}", True, (240,240,200))
        self.pantalla.blit(texto_errores, (w//2 - texto_errores.get_width()//2, h//2 + 40))