# 🎮 CodeShift

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python Version">
  <img src="https://img.shields.io/badge/Library-Pygame-11eeff?style=for-the-badge" alt="Library">
  <img src="https://img.shields.io/badge/Architecture-POO-green?style=for-the-badge" alt="Architecture">
  <img src="https://img.shields.io/badge/Style-8--Bit_Retro-e34c26?style=for-the-badge" alt="Style">
  <img src="https://img.shields.io/badge/Licencia-MIT-yellow.svg?style=for-the-badge" alt="Licencia">
</p>

---

**CodeShift** es un motor de simulación educativa diseñado para potenciar la precisión y velocidad de digitación en entornos de desarrollo. Ambientado en una atmósfera de oficina retro de 8 bits, el sistema desafía al usuario a transcribir sintaxis de programación real bajo un modelo de alta exigencia técnica.

Construido íntegramente bajo los estándares de la **Programación Orientada a Objetos (POO)**, este software es la solución ideal para estudiantes que buscan dominar la sintaxis de Python de manera dinámica y gamificada.

---

## 🖼️ Vista Previa (Preview)

<p align="center">
  <img src="assets/images/instructions.png" width="500" alt="CodeShift Gameplay Preview">
</p>

---

## 💎 Características Principales (Key Features)

* **📟 Estética Retro 8-bit:** Interfaz visual inmersiva que utiliza assets personalizados para recrear un monitor de oficina clásico, optimizando la concentración del programador.

* **🏗️ Arquitectura Robusta (POO):** Diseño modular basado en clases que garantiza la escalabilidad del proyecto:
    * 🛡️ **Encapsulamiento:** Clase `Jugador` con atributos privados (`__puntaje`, `__errores`) para la protección de datos e integridad de estadísticas.
    * 🧬 **Herencia Activa:** Implementación de `DesafioMecanografia` extendiendo de una clase base `Desafio`.

* **⚙️ Motor de Gestión Triple:** Separación de responsabilidades mediante gestores especializados:
    * 🕹️ **GestorJuego:** Control maestro del Game Loop y estados de la aplicación.
    * 🎨 **GestorUI:** Renderizado dinámico de interfaces y fuentes *Press Start 2P*.
    * 🔊 **GestorSonido:** Feedback auditivo mediante efectos de sonido (SFX) para pulsaciones y errores.

* **📊 Sistema de Persistencia:** Integración de un motor de guardado en formato **JSON** (`data/scores.json`) que registra el historial de desempeño de forma automática.

* **⚡ Multiplicador Dinámico:** Lógica de juego que premia la racha de aciertos y penaliza los errores reduciendo el multiplicador de puntos en tiempo real.

---

## 🛠️ Especificaciones Técnicas

* **Lenguaje:** Python 3.x
* **Librería Core:** Pygame (Manejo de eventos, colisiones y multimedia).
* **Fuentes:** Press Start 2P (Estética pixel-art).
* **Almacenamiento:** Serialización de datos en JSON.

---

## 🚀 Implementación Rápida

1. **Clona el repositorio:**
   ```bash
   git clone [https://github.com/JuanCuack/CodeShift.git](https://github.com/JuanCuack/CodeShift.git)
   cd CodeShift
Organización de Archivos Requerida:

2.  **Organización de Archivos Requerida:**
    ```text
    CodeShift/
    ├── assets/
    │   ├── fonts/
    │   ├── images/
    │   └── sfx/
    ├── src/
    │   ├── desafio.py
    │   ├── gestor_juego.py
    │   ├── gestor_sonido.py
    │   ├── gestor_ui.py
    │   └── jugador.py
    ├── data/
    │   └── scores.json
    ├── main.py
    ├── requirements.txt
    ├── LICENSE
    └── README.md
    ```

3.  **Ejecuta la aplicación:**
    ```bash
    pip install -r requirements.txt
    python main.py
    ```

---

## 📈 Casos de Uso
1. **Educación IT:** Herramienta interactiva para laboratorios de programación y práctica de sintaxis.

2. **Entrenamiento de Velocidad:** Benchmark local para mejorar la precisión y KPM (Keys Per Minute).

3. **Base Académica:** Proyecto de referencia para el estudio de POO en Python (Universidad de Cundinamarca).

---

## 📄 Licencia (License)
Este proyecto está bajo la **Licencia MIT**. Consulta el archivo `LICENSE` para más detalles sobre los derechos de uso y distribución.

---

## 👨‍💻 Autor
**JuanCuack** - *Software Engineering Student*

---
