# arreglos_multidimensionales

Este repositorio implementa soluciones en Python para cinco problemas diferentes con arreglos multidimensionales.

## Archivos

- `soluciones.py`: implementación de los 5 problemas + ejecución de ejemplo.

## Problema 1: Análisis de Fuerzas en una Estructura

- Matriz 3x3 de fuerzas.
- Cálculo de fuerza total y reacciones uniformes.
- Cálculo de momentos sobre los ejes con respecto al centro.

## Problema 2: Simulación de Fluido en 3D

- Estructura de datos 3x3x3 con campos (presión, temperatura, velocidad).
- Propagación de ondas de presión mediante promedio de vecinos.

## Problema 3: Análisis de Imágenes Médicas en 3D

- Volumen 3D de intensidad (capas 2D).
- Filtro de suavizado por promedio 3x3 en cada capa para reducir ruido.

## Problema 4: Manejo de Datos de Sensores 5x5

- Data frame 5x5 (5 sensores x 5 momentos).
- Cálculo de medias y desviaciones estándar por fila y columna.

## Problema 5: Transformación de Coordenadas 2D

- Puntos en 2D en un arreglo NX2.
- Transformación con matriz homogénea: rotación + escala + traslación.

## Eficiencia y enfoque

- Uso de NumPy para operaciones vectorizadas (vectorización de matrices es más rápida que loops puros).
- Separación de lógica en funciones permite pruebas unitarias y mejor mantenimiento.
- La simulación y suavizado utilizan métodos simples de vecindario directo, que garantizan O(n) con n=celdas.

## Ejecución

```bash
python soluciones.py
```

Esto imprime los resultados de cada problema con ejemplos predefinidos.
