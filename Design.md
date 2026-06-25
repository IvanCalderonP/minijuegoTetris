# Diseño del videojuego de Tetris en Python y Pygame

## 1. Visión general del diseño

Este documento describe la arquitectura de alto nivel, los componentes principales, las estructuras de datos y los flujos de interacción necesarios para implementar un Tetris clásico en Python con Pygame.

El diseño se basa en los requisitos definidos en `Requerimientos.md` y tiene como objetivo asegurar una implementación modular, mantenible y eficiente.

## 2. Arquitectura general

El sistema se organiza en capas lógicas separadas:

- Capa de dominio de juego: reglas, estado, piezas, tablero, puntuación y niveles.
- Capa de entrada: lectura y procesamiento de eventos de teclado.
- Capa de actualización: gestión del ciclo de juego, temporización, físicas de caída, colisiones y lógica de fijación.
- Capa de presentación: renderizado gráfico, UI y mensajes de estado.
- Capa de control de estado: estados generales de la aplicación y transiciones entre ellos.

Estas capas interactúan a través de interfaces bien definidas para reducir acoplamientos y facilitar pruebas.

## 3. Componentes principales

### 3.1. Motor de juego

Responsable de mantener el estado actual y de aplicar las reglas de Tetris.

Funciones principales:

- Inicializar el tablero y la cola de piezas.
- Actualizar la caída automática de la pieza activa.
- Validar movimientos y rotaciones.
- Detectar colisiones y fijar piezas.
- Eliminar líneas completas.
- Calcular puntuación y avance de nivel.
- Verificar condiciones de Game Over.

### 3.2. Gestor de estado de juego

Mantiene estados de alto nivel:

- `INICIO` / pantalla inicial (opcional).
- `ACTIVE` / juego en curso.
- `PAUSE` / pausa.
- `GAME_OVER` / fin de partida.

Este gestor coordina el paso de control entre la entrada, la actualización y el renderizado.

### 3.3. Módulo de entrada

Captura eventos de teclado y los traduce en comandos:

- mover izquierda.
- mover derecha.
- rotar.
- soft drop.
- hard drop.
- pausa.
- reinicio.

El módulo debe diferenciar entre pulsación inicial y tecla mantenida para permitir una respuesta precisa.

### 3.4. Lógica de piezas y tablero

Define las entidades principales:

- `Tablero`: matriz de 10x20 que almacena bloques fijos.
- `Pieza`: forma actual, orientación, posición, tipo y color.
- `Cola de pieza`: pieza activa y siguiente pieza visible.
- `Generador de piezas`: algoritmo aleatorio seguro que produce la secuencia de piezas.

### 3.5. Renderizador gráfico

Dibuja los distintos elementos en pantalla:

- tablero con celdas y bordes.
- pieza activa y bloques fijados.
- panel de información lateral.
- siguiente pieza en vista previa.
- puntuación, nivel y mensajes de estado.

El renderizador también debe manejar el doble buffer y el ciclo de 60 FPS.

## 4. Estructuras de datos y entidades

### 4.1. Tablero

Representación:

- Estructura principal: matriz bidimensional de 20 filas y 10 columnas.
- Cada celda puede estar vacía o contener un bloque con datos de color y origen.

Responsabilidades:

- Guardar piezas fijadas.
- Comprobar líneas completas.
- Eliminar líneas completas y desplazar filas superiores hacia abajo.
- Validar si una pieza puede ocupar una ubicación.

### 4.2. Pieza

Atributos clave:

- Tipo: `I`, `O`, `T`, `S`, `Z`, `J`, `L`.
- Orientación: 0°, 90°, 180°, 270°.
- Posición de referencia en el tablero.
- Conjunto de bloques relativos que definen su forma.
- Color identificador.

Comportamiento:

- Rotación en incrementos de 90°.
- Generación de coordenadas absolutas para colisiones.
- Rechazo de rotaciones no válidas.

### 4.3. Generador de piezas

Se recomienda usar un algoritmo basado en "bag" para evitar sesgos:

- Cada "bag" contiene las siete piezas oficiales.
- Se mezclan y se extraen en orden aleatorio.
- Cuando se agota un bag, se genera uno nuevo.

El generador debe proveer la siguiente pieza visible en la cola.

### 4.4. Estado del juego

Datos de estado críticos:

- `tablero`.
- `pieza_activa`.
- `pieza_siguiente`.
- `puntuacion_total`.
- `nivel_actual`.
- `lineas_eliminadas`.
- `velocidad_caida`.
- `estado_juego`.
- `contador_lock` (si se usa un lock delay básico).

### 4.5. Sistema de puntuación y niveles

Reglas propuestas:

- 1 línea: puntuación base.
- 2 líneas: puntuación mayor.
- 3 líneas: puntuación mayor.
- 4 líneas (Tetris): puntuación máxima.

Niveles:

- El nivel avanza cada cierto número de líneas eliminadas.
- La velocidad de caída automática se reduce al subir de nivel.
- El panel muestra nivel y progreso implícito.

## 5. Flujo de ejecución

### 5.1. Inicialización

1. Crear instancia del juego.
2. Inicializar Pygame y la ventana.
3. Crear el tablero vacío.
4. Inicializar el generador de piezas y obtener pieza activa y siguiente.
5. Establecer puntuación, nivel y estado inicial.
6. Iniciar el bucle principal.

### 5.2. Bucle principal

El ciclo se compone de tres fases en cada iteración:

1. Entrada: procesar eventos de Pygame.
2. Actualización: actualizar la lógica del juego si el estado es `ACTIVE`.
3. Renderizado: dibujar la pantalla completa.

Debe mantenerse un objetivo de 60 FPS usando un reloj interno.

### 5.3. Actualización de juego

Dentro de `ACTIVE` se ejecutan:

- Procesamiento de comandos de movimiento y rotación.
- Aplicación de soft drop y hard drop.
- Descenso automático en función del tiempo y del nivel.
- Validación de colisiones antes de mover o rotar.
- Fijación de pieza cuando no puede descender.
- Eliminación de líneas completas tras la fijación.
- Actualización de puntuación y nivel.
- Comprobación de Game Over.

### 5.4. Manejo de estado `PAUSE`

- El temporizador de caída se detiene.
- El renderizado continúa mostrando el tablero y un aviso de pausa.
- Solo se aceptan comandos de reanudación o reinicio.

### 5.5. Manejo de estado `GAME_OVER`

- Se detiene la lógica de juego.
- Se muestra la puntuación final y un mensaje de fin de partida.
- Se ofrece la opción de reiniciar.

## 6. Interfaces entre módulos

### 6.1. Entrada -> Motor de juego

El módulo de entrada produce eventos de comando y los envía al motor de juego:

- `mover_izquierda()`.
- `mover_derecha()`.
- `rotar()`.
- `soft_drop()`.
- `hard_drop()`.
- `pausa()`.
- `reiniciar()`.

### 6.2. Motor de juego -> Renderizador

El motor expone el estado actual necesario para el renderizador:

- Tablero y bloques fijados.
- Pieza activa y su posición.
- Pieza siguiente.
- Puntuación y nivel.
- Estado de juego.

### 6.3. Control de estado -> Todas las capas

El gestor de estados decide si la lógica de juego y la entrada deben procesarse y qué pantallas representar.

## 7. Interfaz de usuario

### 7.1. Distribución de la ventana

Se propone una ventana con una división clara:

- Panel principal: tablero de 10x20.
- Panel lateral: información de juego, siguiente pieza, puntuación, nivel, instrucciones y estado.

### 7.2. Representación visual

- Cada tipo de pieza usa un color distintivo.
- El tablero usa una retícula sutil para mejorar la lectura.
- La pieza activa debe ser visible con nitidez dentro del tablero.
- Los bloques fijados y la pieza activa usan colores sólidos con bordes definidos.

### 7.3. Mensajes y feedback

- Mostrar texto de “Game Over” en el centro cuando el juego termina.
- Mostrar un indicador de “Pausa” cuando el juego está detenido.
- Mostrar el siguiente bloque y las estadísticas de forma legible.
- Incluir etiquetas de control: izquierda, derecha, rotar, soft drop, hard drop, pausar, reiniciar.

## 8. Reglas de colisión y fijación

### 8.1. Validación de movimientos

- Antes de desplazar o rotar, calcular la nueva ubicación de los bloques.
- Verificar que cada celda destino esté dentro del tablero y esté vacía.
- Si la validación falla, la acción se cancela.

### 8.2. Reglas de rotación

- Rotar la pieza en 90°.
- Si la rotación colisiona con un muro o bloque, aplicar un ajuste de posición mínimo cuando sea posible.
- Si no existe ajuste posible, rechazar la rotación.

### 8.3. Fijación de pieza

- Cuando la pieza activa no puede descender más, marcarla como fija.
- Transferir los bloques de la pieza al tablero.
- Iniciar el proceso de eliminación de líneas completas.

## 9. Detalles de temporización

### 9.1. Caída automática

- La velocidad de caída se define por un intervalo de tiempo entre pasos de descenso.
- El intervalo se reduce al subir de nivel.
- El juego debe medir el tiempo con precisión para que la caída sea independiente de la velocidad de renderizado.

### 9.2. Soft Drop

- Mientras se mantenga la tecla de soft drop, la pieza debe avanzar a una tasa mayor que la caída automática.
- Soft drop no debe fijar inmediatamente la pieza solo por estar activa.

### 9.3. Hard Drop

- Hard drop calcula la posición de aterrizaje instantánea.
- La pieza se fija inmediatamente al aterrizar.
- El comando debe ejecutarse en una sola actualización.

## 10. Manejo de errores y condiciones límite

### 10.1. Game Over por spawn

- Si la nueva pieza no puede aparecer en la ubicación inicial sin colisionar, el juego entra en `GAME_OVER`.

### 10.2. Estado inválido del tablero

- El motor debe protegerse contra estados en los que el tablero contenga bloques fuera de rango o coordenadas duplicadas.
- Las transiciones de estado deben ser atómicas desde la perspectiva de la lógica de juego.

### 10.3. Reinicio seguro

- Reiniciar debe restaurar todos los datos de juego a un estado consistente y reproducible.
- Debe descartar cualquier pieza activa anterior y regenerar la secuencia.

## 11. Consideraciones de rendimiento

- Separar la lógica de actualización del renderizado para mantener 60 FPS.
- Evitar iteraciones innecesarias sobre el tablero en cada frame.
- Renderizar solo los elementos visibles y minimamente necesarios.
- Usar estructuras de datos simples y operaciones deterministas.

## 12. Extensibilidad futura

Este diseño permite agregar en el futuro:

- Pantallas adicionales (inicio, resultados, opciones).
- Mejores algoritmos de rotación.
- Guardado de récords.
- Modos de juego alternativos.

## 13. Terminología

- `Ficha` / `Pieza`: el tetromino en movimiento.
- `Tablero`: el área de juego de 10x20.
- `Soft Drop`: caída acelerada controlada.
- `Hard Drop`: caída instantánea y fijación.
- `Tetris`: eliminación simultánea de cuatro líneas.
- `Bag`: conjunto aleatorio de las siete piezas.

---

Este documento define la estructura de diseño necesaria para implementar el juego y habilita la creación de los documentos de tareas y pruebas sin necesidad de volver a analizar los requisitos.
