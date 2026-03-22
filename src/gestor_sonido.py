import os, pygame

class GestorSonido:
    def __init__(self, base_dir):
        pygame.mixer.init()
        self.base = base_dir
        self.sfx_tecla = None
        self.sfx_error = None
        self.cargar()

    def cargar(self):
        ruta_tecla = os.path.join(self.base, "assets", "sfx", "key.wav")
        ruta_error = os.path.join(self.base, "assets", "sfx", "error.wav")
        try:
            if os.path.exists(ruta_tecla):
                self.sfx_tecla = pygame.mixer.Sound(ruta_tecla)
            if os.path.exists(ruta_error):
                self.sfx_error = pygame.mixer.Sound(ruta_error)
        except:
            print("Error al cargar sonidos")

    def reproducir_tecla(self):
        if self.sfx_tecla:
            try: self.sfx_tecla.play()
            except: pass

    def reproducir_error(self):
        if self.sfx_error:
            try: self.sfx_error.play()
            except: pass
