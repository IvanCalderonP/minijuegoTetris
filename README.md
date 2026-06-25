Proyecto de un videojuego clásico de Tetris desarrollado en Python usando Pygame.


- `Requerimientos.md` — Especificación exhaustiva de requisitos funcionales, no funcionales e implícitos.
- `Design.md` — Diseño de la arquitectura, componentes, estructuras de datos y flujos de ejecución.
- `Tareas.md` — Plan de implementación organizado en módulos y fases.
- `tetris.py` — Motor de juego con lógica de piezas, tablero, colisiones, puntuación y niveles.
- `main.py` — Aplicación Pygame con entrada, renderizado, UI y control de estados.


    1. Solicitud inicial para generar `Requerimientos.md` con todos los requisitos de un Tetris clásico en Python y Pygame.
Prompt Utilizado
      Quiero desarrollar un videojuego clásico de Tetris utilizando Python y Pygame.
    
    Actúa como un Arquitecto de Software Senior especializado en Specification Driven Development (SDD).
    
    Analiza el proyecto y genera únicamente el archivo Requerimientos.md.
    
    El documento debe ser exhaustivo y profesional, definiendo todo lo necesario para que posteriormente puedan crearse los archivos Diseño.md, Tareas.md y Test.md sin necesidad de volver a analizar los requisitos.
    
    El juego debe incluir como mínimo:
    
    Tablero clásico de Tetris de 10 columnas por 20 filas.
    Piezas oficiales I, O, T, S, Z, J y L.
    Generación aleatoria de piezas.
    Movimiento lateral izquierda y derecha.
    Rotación de piezas.
    Caída automática de piezas.
    Soft Drop.
    Hard Drop.
    Detección de colisiones con bordes y piezas existentes.
    Fijación de piezas al tocar el suelo o una pieza ya colocada.
    Eliminación de líneas completas.
    Sistema de puntuación basado en líneas eliminadas.
    Sistema de niveles.
    Incremento progresivo de velocidad según el nivel.
    Vista previa de la siguiente pieza.
    Pantalla de Game Over.
    Reinicio de partida.
    Interfaz gráfica moderna y clara.
    Rendimiento estable a 60 FPS.
    Además de estos requisitos explícitos, identifica y documenta cualquier requisito implícito necesario para que una implementación de Tetris sea completa y funcional.
    No generes código.
    No generes diseño técnico.
    No generes diagramas.
    No generes tareas de implementación.
    
    Entrega únicamente el contenido completo de Requerimientos.md.
2. Solicitud para generar `Design.md` basado en los requisitos y orientado a una implementación modular y mantenible.
3. Solicitud para generar `Tareas.md` con el plan de desarrollo a partir de los requisitos y diseño.
4. Solicitud para desarrollar el juego completo usando los requisitos y el diseño previamente definidos.


- Generar la especificación de requisitos sin código, diagramas ni diseño técnico.
- Generar el diseño del sistema basándose en la especificación de requisitos.
- Generar la lista de tareas necesaria para implementar el juego.
- Implementar el juego completo en Python y Pygame con la arquitectura definida.

Ejecución

Instalar dependencias:

```bash
python3 -m pip install pygame
```

Ejecutar el juego:

```bash
python3 main.py
```

Dependencias

- Python 3
- Pygame
