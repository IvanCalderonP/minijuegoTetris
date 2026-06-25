# Tareas para el desarrollo del videojuego de Tetris en Python y Pygame

## 1. Introducción

Este documento desglosa el trabajo necesario para implementar el videojuego de Tetris descrito en `Requerimientos.md` y diseñado en `Design.md`.

Las tareas están organizadas por funcionalidades, módulos y etapas, con el fin de facilitar la planificación y ejecución por un equipo de desarrollo.

## 2. Objetivos principales

- Construir la mecánica central de Tetris.
- Implementar una interfaz gráfica clara y moderna en Pygame.
- Garantizar una experiencia estable a 60 FPS.
- Cubrir todos los requisitos funcionales y no funcionales.

## 3. Módulos y tareas

### 3.1. Configuración inicial del proyecto

- Crear estructura de proyecto base.
- Definir el punto de entrada principal.
- Configurar dependencias mínimas de Python y Pygame.
- Crear y documentar el entorno de ejecución.

### 3.2. Modelo de datos y entidades

- Definir la entidad `Tablero` como matriz 10x20.
- Definir la entidad `Pieza` con tipo, orientación, posición y color.
- Definir la entidad `Generador de piezas` con la lógica de bag.
- Crear estructura de estado de juego para `pieza_activa`, `pieza_siguiente`, `puntuacion`, `nivel`, `lineas_eliminadas`, `estado_juego` y temporizadores.

### 3.3. Lógica de movimiento y colisión

- Implementar validación de colisiones con los bordes del tablero.
- Implementar validación de colisiones con bloques fijados.
- Implementar movimiento lateral de la pieza activa.
- Implementar rotación de piezas con comprobación de espacio.
- Implementar ajuste de rotación (kick) básico.

### 3.4. Caída de piezas

- Implementar caída automática de la pieza activa.
- Implementar temporizador de caída dependiente del nivel.
- Implementar Soft Drop con aceleración de caída.
- Implementar Hard Drop con fijación inmediata al aterrizar.
- Implementar lock delay básico si se decide usar.

### 3.5. Fijación y eliminación de líneas

- Implementar fijación de piezas cuando ya no puedan descender.
- Transferir bloques de la pieza activa al tablero al fijar.
- Detectar filas completas.
- Eliminar líneas completas y desplazar filas superiores.
- Calcular el número de líneas eliminadas en una sola fijación.

### 3.6. Puntuación y niveles

- Implementar cálculo de puntuación por líneas eliminadas.
- Asignar valores crecientes según 1, 2, 3 o 4 líneas eliminadas simultáneamente.
- Implementar avance de nivel basado en líneas eliminadas.
- Ajustar la velocidad de caída según el nivel.

### 3.7. Gestión de estados de juego

- Implementar estado `ACTIVE` para la jugabilidad.
- Implementar estado `PAUSE` para detener la caída y mostrar aviso.
- Implementar estado `GAME_OVER` para fin de partida.
- Implementar reinicio de partida desde `GAME_OVER` o desde controles.

### 3.8. Interfaz de usuario y renderizado

- Diseñar la ventana principal con tablero y panel lateral.
- Renderizar cuadrícula, bloques y pieza activa.
- Mostrar pieza siguiente en vista previa.
- Mostrar puntuación, nivel, estado y controles.
- Mostrar mensajes de `PAUSA` y `GAME OVER`.
- Asegurar diseño visual moderno y legible.

### 3.9. Entrada de usuario

- Capturar eventos de teclado en Pygame.
- Mapear teclas para mover izquierda, mover derecha, rotar, soft drop, hard drop, pausa y reinicio.
- Gestionar pulsación inicial y tecla mantenida.
- Ignorar entradas no válidas sin afectar el juego.

### 3.10. Rendimiento y ciclo principal

- Implementar bucle principal separado en entrada, actualización y renderizado.
- Integrar reloj de Pygame para estabilizar a 60 FPS.
- Optimizar actualización para evitar cálculos innecesarios.
- Garantizar que el renderizado se produzca de forma eficiente.

### 3.11. Pruebas y validación

- Definir casos básicos de prueba para movimientos y rotación.
- Verificar generación de piezas y vista previa.
- Verificar fijación, eliminación de líneas, puntuación y niveles.
- Verificar transiciones de estados: `ACTIVE`, `PAUSE`, `GAME_OVER`, reinicio.
- Validar rendimiento estable en 60 FPS.

## 4. Fases sugeridas de implementación

### 4.1. Fase 1: Base del motor de juego

- Estructura del proyecto y punto de entrada.
- Representación del tablero y piezas.
- Generación aleatoria de piezas.
- Movimiento lateral básico.
- Rotación básica y detección de colisión.
- Caída automática sin interfaz.

### 4.2. Fase 2: Mecánicas de Tetris completas

- Soft drop y hard drop.
- Fijación de piezas.
- Eliminación de líneas completas.
- Puntuación y niveles.
- Detección de Game Over.

### 4.3. Fase 3: UI e interacción

- Renderizado del tablero y piezas.
- Panel de información con puntuación, nivel y siguiente pieza.
- Mensajes de estado y reinicio.
- Controles completos de teclado.

### 4.4. Fase 4: Ajustes y estabilidad

- Refinar la experiencia de usuario.
- Ajustar la velocidad de caída por nivel.
- Verificar 60 FPS y optimizar donde sea necesario.
- Realizar pruebas de casos límite.

## 5. Dependencias y entregables

- Entregable principal: juego funcional de Tetris en Python/Pygame.
- Entregable intermedio: motor de juego con validación de piezas y tablero.
- Entregable de interfaz: UI clara con panel de información y vista previa.
- Entregable final: juego completo con reinicio, Game Over, puntuación y niveles.

## 6. Consideraciones adicionales

- Priorizar primero la lógica de juego por encima del estilo visual.
- Mantener el código modular para facilitar pruebas y futuras mejoras.
- Documentar claramente cualquier regla de puntuación, nivel y generación de piezas.
- Asegurar que el reinicio restablece por completo el estado de la partida.
