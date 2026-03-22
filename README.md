🎮 CodeShift: Typing Challenge Engine
<p align="center">
<img src="https://img.shields.io/badge/Version-1.0.0-blue?style=for-the-badge" />
<img src="https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white" />
<img src="https://img.shields.io/badge/Library-Pygame-11eeff?style=for-the-badge&logo=python&logoColor=white" />
<img src="https://img.shields.io/badge/Architecture-POO-green?style=for-the-badge" />
</p>

🚀 Resumen del Proyecto
CodeShift es un simulador educativo desarrollado para fortalecer la precisión y velocidad de digitación en programadores. Inspirado en una estética de oficina retro de 8 bits, el juego desafía al usuario a transcribir líneas de código exactas bajo un sistema de multiplicadores y penalizaciones en tiempo real.


🛠️ Stack Tecnológico
Lenguaje: Python 3.x.

Motor Gráfico: Pygame (Manejo de Game Loop, eventos y renderizado).

Persistencia: JSON (Sistema de almacenamiento local de High Scores).

🏗️ Arquitectura de Software
Siguiendo los estándares de Programación Orientada a Objetos (POO) detallados en la documentación técnica, el motor se divide en:

Encapsulamiento: Uso de atributos privados (__nombre, __puntaje) en la clase Jugador para proteger la integridad de los datos.

Herencia: Implementación de una clase base Desafio extendida por DesafioMecanografia para la gestión de niveles.

Patrón de Gestores: Separación de responsabilidades mediante:

GestorJuego: Controla los estados (Menú, Instrucciones, Jugando, Resultados).

GestorUI: Administra el renderizado de fuentes y assets visuales.

GestorSonido: Maneja la retroalimentación auditiva del teclado y errores.

🎮 Instrucciones de Ejecución
Instalar dependencias:

Bash
pip install pygame
Lanzar el juego:

Bash
python main.py
Controles:

ENTER: Navegar por menús y validar líneas de código.

TECLADO: Escribir las instrucciones exactamente como aparecen en pantalla.

📂 Estructura del Repositorio
src/: Núcleo de la lógica y clases POO.

assets/: Recursos multimedia (Imágenes, Fuentes PressStart2P, SFX).

data/: Almacenamiento de scores.json.

Desarrollador: Juan José Useche Quesada