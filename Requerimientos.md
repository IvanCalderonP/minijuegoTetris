# Requerimientos para el videojuego de Tetris en Python y Pygame

## 1. Introducción

Este documento describe de forma exhaustiva los requisitos funcionales, no funcionales e implícitos necesarios para desarrollar una implementación completa y profesional de un videojuego clásico de Tetris usando Python y Pygame.

El propósito es proporcionar una especificación clara y estable que sirva como base para los documentos posteriores: Diseño.md, Tareas.md y Test.md.

## 2. Objetivo del producto

Construir un juego de Tetris jugable y pulido que cumpla con los requisitos clásicos del género y que funcione de forma fluida en un entorno de escritorio con Pygame.

El juego debe ser accesible y proporcionar una experiencia coherente con las expectativas actuales de una interfaz gráfica moderna.

## 3. Alcance

El alcance incluye:

- Implementación de la mecánica de juego principal de Tetris.
- Interfaz gráfica con tablero, piezas, información de juego y controles.
- Logística completa de generación de piezas, colisiones, fijación, eliminación de líneas, puntuación, niveles y fin de partida.
- Controles de usuario para movimiento, rotación, caída y reinicio.

No incluye:

- Multiplayer en red.
- Editor de piezas personalizado.
- Modos de juego alternativos que no sean el Tetris estándar.

## 4. Requisitos funcionales

### 4.1. Tablero de juego

1. El tablero debe tener una dimensión fija de 10 columnas y 20 filas.
2. Cada celda del tablero representa una unidad de espacio en el que puede ubicarse un bloque de una pieza.
3. El tablero debe ser claramente visible en la pantalla con límites y una cuadrícula opcional que facilite la lectura.
4. El área de juego debe ser independiente de los paneles de información auxiliares (nivel, puntuación, siguiente pieza).

### 4.2. Piezas oficiales

1. El juego debe incluir las siete piezas oficiales de Tetris: I, O, T, S, Z, J y L.
2. Cada pieza debe estar representada con la forma correcta y debe poder rotarse en incrementos de 90 grados.
3. La pieza O debe mantener su orientación al rotar, sin cambiar su forma.

### 4.3. Generación aleatoria de piezas

1. Las piezas deben generarse de forma aleatoria respetando un algoritmo que evite sesgos extremos.
2. Debe existir un mecanismo de “siguiente pieza” que permita visualizar la próxima pieza antes de que entre en juego.
3. Cada nueva pieza debe aparecer en la posición de inicio del tablero, centralizada horizontalmente en la parte superior.

### 4.4. Movimiento lateral

1. El jugador debe poder desplazar la pieza activa hacia la izquierda y hacia la derecha.
2. El movimiento lateral debe respetar las colisiones con los bordes del tablero.
3. El movimiento lateral debe respetar las colisiones con piezas ya fijadas en el tablero.

### 4.5. Rotación de piezas

1. El jugador debe poder rotar la pieza activa en sentido horario y/o antihorario según controles definidos.
2. La rotación debe verificar el espacio disponible antes de aplicarse.
3. Si la rotación provoca intersección con otro bloque o fuera del tablero, debe rechazarse o ajustarse mediante un sistema de “kick” básico compatible con la jugabilidad clásica.

### 4.6. Caída automática

1. La pieza activa debe descender automáticamente con una cadencia constante mientras el jugador no indique otra acción.
2. La velocidad de caída automática debe depender del nivel actual.
3. La caída automática debe detenerse temporalmente mientras el juego esté en pausa.

### 4.7. Soft Drop

1. El jugador debe poder activar un soft drop para acelerar la caída de la pieza activa.
2. El soft drop debe aumentar la velocidad de la caída mientras se mantenga activa la tecla correspondiente.
3. El soft drop no debe fijar la pieza automáticamente al primer contacto; la pieza solo se fija cuando se detiene y se cumple el tiempo de lock correcto.

### 4.8. Hard Drop

1. El jugador debe poder activar un hard drop para enviar la pieza activa inmediatamente hasta el punto de contacto.
2. Al realizar hard drop, la pieza debe bajar hasta la posición más baja sin superponer bloques existentes ni salir del tablero.
3. El hard drop debe fijar la pieza inmediatamente una vez que aterriza.

### 4.9. Detección de colisiones

1. El sistema debe detectar colisiones entre la pieza activa y los bordes del tablero.
2. El sistema debe detectar colisiones entre la pieza activa y cualquier bloque ya fijado.
3. La detección de colisiones debe funcionar para movimiento lateral, rotación y caída.

### 4.10. Fijación de piezas

1. Una pieza debe fijarse cuando ya no puede descender más debido al suelo o a bloques fijados debajo.
2. Una vez fijada, la pieza debe convertirse en parte del tablero permanente.
3. La fijación debe activar la comprobación de líneas completas.

### 4.11. Eliminación de líneas completas

1. El juego debe detectar cuando una fila del tablero está completamente ocupada por bloques.
2. Todas las filas completas deben eliminarse inmediatamente tras fijar una pieza.
3. Las filas superiores deben caer para rellenar los huecos dejados por las filas eliminadas.
4. Debe poder eliminarse más de una línea en una sola fijación.

### 4.12. Sistema de puntuación

1. El juego debe sumar puntos cuando se eliminan líneas completas.
2. El sistema de puntuación debe distinguir el número de líneas eliminadas simultáneamente (por ejemplo: 1 línea, 2 líneas, 3 líneas, Tetris de 4 líneas) con valores incrementales.
3. La puntuación debe reflejar el nivel actual o un multiplicador creciente para incentivar el progreso.
4. La partida debe mostrar la puntuación total actual en pantalla.

### 4.13. Sistema de niveles

1. El juego debe incluir un contador de nivel que avance conforme a un umbral definido de líneas eliminadas.
2. El nivel debe aumentar de forma coherente con el avance del jugador.
3. El nivel actual debe mostrarse en la interfaz.

### 4.14. Incremento de velocidad según el nivel

1. La velocidad de caída automática debe incrementarse progresivamente con el nivel.
2. Cada nivel debe ser más desafiante que el anterior mediante un intervalo de tiempo menor de caída.
3. El incremento debe ser gradual y perceptible, sin romper la jugabilidad antes de tiempo.

### 4.15. Vista previa de la siguiente pieza

1. La interfaz debe mostrar claramente la siguiente pieza que entrará en juego.
2. La vista previa debe actualizarse inmediatamente después de que la pieza activa se fije.
3. La vista previa debe representar la forma de la pieza con claridad e identidad cromática.

### 4.16. Game Over

1. El juego debe entrar en estado de Game Over cuando la siguiente pieza no puede aparecer en la posición de inicio sin colisionar.
2. En Game Over, la partida activa debe detenerse y mostrarse una pantalla de fin de juego.
3. La pantalla de Game Over debe mostrar al menos la puntuación final y una opción clara para reiniciar.

### 4.17. Reinicio de partida

1. El juego debe permitir reiniciar la partida desde el estado de Game Over.
2. El reinicio debe restaurar el tablero vacío, la puntuación a cero, el nivel inicial y la generación de piezas desde un nuevo estado.
3. El reinicio debe ser accesible mediante un botón en pantalla y/o una tecla definida.

### 4.18. Interfaz gráfica moderna y clara

1. La presentación visual debe ser limpia, consistente y de aspecto moderno.
2. El tablero y los paneles de información deben organizarse de forma legible.
3. Los colores de las piezas deben ser distintos y coherentes con las convenciones de Tetris.
4. Debe haber retroalimentación visual clara para eventos importantes: fijación de pieza, línea eliminada, cambio de nivel y Game Over.
5. Los textos de puntuación, nivel y siguiente pieza deben ser fáciles de leer.

### 4.19. Rendimiento estable a 60 FPS

1. La aplicación debe renderizar y actualizar la pantalla a 60 frames por segundo en condiciones normales.
2. Las lógicas de juego, entradas y renderizado deben estar sincronizadas con una tasa de actualización constante.
3. El juego debe mantener 60 FPS en el equipo objetivo mientras no se produzcan bloqueos significativos y sin input lag perceptible.

## 5. Requisitos no funcionales

### 5.1. Calidad de experiencia

1. El juego debe ser fluido y responder de forma inmediata a los controles.
2. Las animaciones y transiciones deben ser suaves y no producir sacudidas perceptibles.
3. El tiempo de respuesta ante pulsaciones debe ser mínimo.

### 5.2. Robustez

1. La aplicación debe manejar entradas rápidas y repetidas sin comportarse de forma errática.
2. El juego debe manejar transiciones de estado sin producir errores ni condiciones inconsistentes.
3. Debe garantizarse que la lógica de fijación y eliminación de líneas no genere bloqueos en el tablero.

### 5.3. Usabilidad

1. Los controles deben ser intuitivos y compatibles con el teclado estándar.
2. El juego debe mostrar instrucciones mínimas de control dentro de la interfaz o en una pantalla de ayuda.
3. El reinicio y la pausa deben ser acciones fácilmente accesibles.

### 5.4. Portabilidad y requisitos técnicos

1. El juego debe estar desarrollado en Python y usar la biblioteca Pygame para la interfaz gráfica.
2. Debe ser capaz de ejecutarse en un entorno de escritorio compatible con Pygame.
3. Debe tener un punto de entrada único y fácil de ejecutar.

### 5.5. Mantenibilidad

1. El comportamiento del juego debe estar definido por reglas claras y documentadas en la especificación.
2. Cualquier restricción de algoritmo importante (generación de piezas, sistema de niveles, etc.) debe definirse en la documentación de requisitos.
3. El código resultante debe poder separarse en capas de lógica de juego, visualización y gestión de estado.

### 5.6. Accesibilidad implícita

1. El contraste entre el fondo y el texto debe ser suficiente para facilitar la lectura.
2. Los colores utilizados para las piezas deben ser distinguibles por un amplio público.
3. Se debe evitar depender únicamente de un solo canal visual para informar al jugador (por ejemplo, usar color junto con formas o contornos).

## 6. Requisitos implícitos adicionales

### 6.1. Gestión de estados de juego

1. El juego debe contar con estados claramente definidos: inicio, jugabilidad activa, pausa, Game Over y reinicio.
2. El estado actual debe controlarse de forma centralizada para evitar transiciones inconsistentes.
3. El juego debe permitir pausar y reanudar sin perder el estado del tablero ni la pieza activa.

### 6.2. Manejo de entrada

1. El sistema de entradas debe detectar con precisión pulsaciones y mantenimientos de teclas.
2. Los comandos de control deben incluir al menos: mover izquierda, mover derecha, rotar, soft drop, hard drop, pausa y reinicio.
3. El juego debe ignorar entradas no definidas sin interrumpir el flujo.

### 6.3. Inicialización y reinicio

1. Al iniciar la aplicación, el tablero debe comenzar vacío y la puntuación debe ser cero.
2. El primer nivel debe ser el nivel inicial definido como estado base.
3. La cola de piezas debe inicializarse con al menos la pieza activa y la próxima pieza visible.

### 6.4. Validación y seguridad de estado

1. El juego debe validar que ninguna pieza salga de los límites del tablero durante su colocación.
2. El tablero debe mantenerse en un estado válido después de cada actualización de jugada.
3. Debe haber reglas claras para el manejo de casos límite, como la presencia de bloques en la fila superior tras una fijación.

### 6.5. Gestión de recursos gráficos

1. La representación gráfica debe actualizarse solo cuando sea necesario, manteniendo eficiencia.
2. Los tamaños de los elementos visuales deben adaptarse a la resolución de la ventana de juego de forma coherente.
3. La interfaz debe evitar renderizados redundantes que puedan degradar el rendimiento.

### 6.6. Feedback del jugador

1. El juego debe proporcionar retroalimentación instantánea para acciones importantes: caída, rotación, línea eliminada y cambio de nivel.
2. La interfaz debe mostrar mensajes claros cuando se alcanza Game Over o se reinicia la partida.
3. Debe existir un indicador para la pieza siguiente.

### 6.7. Control del ciclo de juego

1. El bucle principal debe separar la lógica de entrada, actualización y renderizado.
2. El avance del juego debe ser independiente de la frecuencia de renderizado, siempre que sea compatible con 60 FPS.
3. El temporizador de caída debe ser confiable y no depender de fotogramas inexactos.

### 6.8. Experiencia clásica y consistencia

1. La jugabilidad debe respetar la experiencia clásica de Tetris.
2. Los valores de puntuación y niveles deben ser consistentes y previsibles.
3. La vista previa de la próxima pieza y el contador de nivel deben permitir una toma de decisiones estratégicas.

## 7. Criterios de aceptación

1. El juego presenta un tablero de 10x20 y permite mover y rotar las piezas oficiales.
2. La pieza activa desciende automáticamente y puede acelerarse con soft drop o lanzarse con hard drop.
3. Los bloques se fijan correctamente, se eliminan líneas completas y el tablero se actualiza sin inconsistencias.
4. El sistema de puntuación y niveles funciona y se refleja correctamente en pantalla.
5. La partida termina con Game Over cuando no es posible ubicar la siguiente pieza.
6. El jugador puede reiniciar la partida, restableciendo el estado del juego.
7. La interfaz es clara, moderna y mantiene un rendimiento de 60 FPS.

## 8. Definiciones y supuestos

- "Soft Drop": descenso acelerado controlado por el jugador sin fijación inmediata.
- "Hard Drop": descenso instantáneo hasta el punto de contacto y fijación automática.
- "Nivel": una medida de progresión que incrementa la velocidad de caída.
- "Tetris": eliminación de cuatro líneas simultáneas con una sola pieza.

Se asume que el usuario juega con teclado en un entorno de escritorio y que la biblioteca Pygame está disponible para la ejecución.
