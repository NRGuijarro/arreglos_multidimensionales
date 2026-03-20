import numpy as np

# Problema 1: Análisis de Fuerzas en una Estructura 3x3
# Cada celda de la matriz representa una fuerza aplicada en un nodo.
# Se calcula la fuerza resultante total y se asignan reacciones uniformes, además de momentos básicos.
def problema1_analisis_fuerzas(fuerzas):
    fuerzas = np.array(fuerzas, dtype=float)
    if fuerzas.shape != (3, 3):
        raise ValueError("La matriz de fuerzas debe ser de tamaño 3x3")

    total = np.sum(fuerzas)
    promedio = total / fuerzas.size

    # Reacción estructural simplificada: reacción igual y opuesta
    reacciones = -promedio * np.ones_like(fuerzas)

    # Cálculo de momento en x, y respecto al centro (i=1,j=1)
    indices = np.indices(fuerzas.shape)
    dx = indices[0] - 1  # distancia en filas
    dy = indices[1] - 1  # distancia en columnas
    momento_x = np.sum(fuerzas * dy)  # momento alrededor de eje x (proporcional a dy)
    momento_y = np.sum(fuerzas * dx)  # momento alrededor de eje y (proporcional a dx)

    return {
        'fuerzas': fuerzas,
        'fuerza_total': total,
        'reacciones': reacciones,
        'momento_x': momento_x,
        'momento_y': momento_y,
    }


# Problema 2: Simulación de Fluido en una Cuadrícula 3x3x3
# Cada celda contiene presión, temperatura y velocidad (vx, vy, vz).
# Se realiza la propagación de ondas de presión por vecinos directos.

def crear_estado_fluido(base_pressure=100000.0, base_temp=300.0):
    # Matriz con estructura (z, y, x)
    estado = np.zeros((3, 3, 3), dtype=[('p', 'f8'), ('T', 'f8'), ('vx', 'f8'), ('vy', 'f8'), ('vz', 'f8')])
    for z in range(3):
        for y in range(3):
            for x in range(3):
                estado[z, y, x]['p'] = base_pressure + np.random.uniform(-2000, 2000)
                estado[z, y, x]['T'] = base_temp + np.random.uniform(-5, 5)
                estado[z, y, x]['vx'] = np.random.uniform(-1, 1)
                estado[z, y, x]['vy'] = np.random.uniform(-1, 1)
                estado[z, y, x]['vz'] = np.random.uniform(-1, 1)
    return estado


def propagar_presion(estado, pasos=5, coef_relajacion=0.5):
    estado = estado.copy()
    for paso in range(pasos):
        nuevo = estado.copy()
        for z in range(3):
            for y in range(3):
                for x in range(3):
                    vecinos = []
                    for dz, dy, dx in [(-1,0,0),(1,0,0),(0,-1,0),(0,1,0),(0,0,-1),(0,0,1)]:
                        nz, ny, nx = z+dz, y+dy, x+dx
                        if 0 <= nz < 3 and 0 <= ny < 3 and 0 <= nx < 3:
                            vecinos.append(estado[nz, ny, nx]['p'])
                    if vecinos:
                        p_prom = np.mean(vecinos)
                        nuevo[z, y, x]['p'] = estado[z, y, x]['p'] * (1-coef_relajacion) + p_prom * coef_relajacion
        estado = nuevo
    return estado


# Problema 3: Análisis de Imágenes Médicas en 3D
# Volumen 3D con ruido, aplicamos filtro promedio 3x3 para cada capa XY.

def suavizado_volumen(volumen):
    volumen = np.array(volumen, dtype=float)
    if volumen.ndim != 3:
        raise ValueError("El volumen debe ser tridimensional")
    z_max, y_max, x_max = volumen.shape
    resultado = np.zeros_like(volumen)

    # Filtro de promedio 3x3 en cada capa
    for z in range(z_max):
        for y in range(y_max):
            for x in range(x_max):
                vecinos = []
                for dy in (-1, 0, 1):
                    for dx in (-1, 0, 1):
                        ny, nx = y + dy, x + dx
                        if 0 <= ny < y_max and 0 <= nx < x_max:
                            vecinos.append(volumen[z, ny, nx])
                resultado[z, y, x] = np.mean(vecinos)

    return resultado


# Problema 4: Manejo de Datos en una Tabla de Sensores 5x5
# Cálculo de medias y desviaciones estándar por fila (momento) y columna (sensor).

def analisis_sensores(datos):
    datos = np.array(datos, dtype=float)
    if datos.shape != (5, 5):
        raise ValueError("Los datos deben ser de tamaño 5x5")

    medias_filas = np.mean(datos, axis=1)
    std_filas = np.std(datos, axis=1, ddof=0)
    medias_columnas = np.mean(datos, axis=0)
    std_columnas = np.std(datos, axis=0, ddof=0)

    return {
        'medias_filas': medias_filas,
        'std_filas': std_filas,
        'medias_columnas': medias_columnas,
        'std_columnas': std_columnas,
    }


# Problema 5: Transformación de Coordenadas en un Sistema Cartesiano
# Matriz de puntos 2D, se aplica rotación, escalado y traslación.

def transformar_puntos(puntos, rotacion_rad=0.0, escala=(1.0, 1.0), traslacion=(0.0, 0.0)):
    puntos = np.array(puntos, dtype=float)
    if puntos.ndim != 2 or puntos.shape[1] != 2:
        raise ValueError("Los puntos deben ser un arreglo de forma (n,2)")

    cos_r = np.cos(rotacion_rad)
    sin_r = np.sin(rotacion_rad)
    matriz_transformacion = np.array([
        [escala[0] * cos_r, -escala[1] * sin_r, traslacion[0]],
        [escala[0] * sin_r, escala[1] * cos_r, traslacion[1]],
        [0, 0, 1]
    ])

    puntos_homogeneos = np.hstack([puntos, np.ones((puntos.shape[0], 1))])
    transformados = (matriz_transformacion @ puntos_homogeneos.T).T

    return transformados[:, :2]


if __name__ == '__main__':
    # Caso de uso de cada problema con valores de ejemplo.

    # Problema 1
    fuerzas_3x3 = [[10, -5, 15], [0, -10, 5], [20, -15, 10]]
    res1 = problema1_analisis_fuerzas(fuerzas_3x3)
    print('--- Problema 1: Análisis de Fuerzas ---')
    print('Fuerzas:\n', res1['fuerzas'])
    print('Fuerza total:', res1['fuerza_total'])
    print('Reacciones estimadas:\n', res1['reacciones'])
    print('Momento x:', res1['momento_x'], 'Momento y:', res1['momento_y'])

    # Problema 2
    estado_fluido = crear_estado_fluido()
    estado_propagado = propagar_presion(estado_fluido, pasos=8, coef_relajacion=0.4)
    print('\n--- Problema 2: Simulación de Fluido ---')
    print('Presión inicial (capa z=1):\n', estado_fluido[1]['p'])
    print('Presión propagada (capa z=1):\n', estado_propagado[1]['p'])

    # Problema 3
    volumen_original = np.random.normal(loc=1000, scale=150, size=(4, 4, 4))
    volumen_suavizado = suavizado_volumen(volumen_original)
    print('\n--- Problema 3: Imágenes Médicas 3D ---')
    print('Volumen original [0][..]:\n', volumen_original[0])
    print('Volumen suavizado [0][..]:\n', volumen_suavizado[0])

    # Problema 4
    datos_sensores = np.array([
        [21.2, 20.8, 22.5, 23.0, 21.7],
        [21.4, 20.9, 22.6, 23.1, 21.8],
        [21.5, 21.0, 22.4, 23.2, 21.6],
        [21.8, 21.1, 22.7, 23.3, 21.9],
        [22.0, 21.2, 22.8, 23.4, 22.0],
    ])
    res4 = analisis_sensores(datos_sensores)
    print('\n--- Problema 4: Datos de Sensores ---')
    print('Medias por fila:', res4['medias_filas'])
    print('Std por fila:', res4['std_filas'])
    print('Medias por columna:', res4['medias_columnas'])
    print('Std por columna:', res4['std_columnas'])

    # Problema 5
    puntos = np.array([[0,0], [1,0], [0,1], [1,1]])
    puntos_trans = transformar_puntos(puntos, rotacion_rad=np.pi/6, escala=(1.2,1.2), traslacion=(2, -1))
    print('\n--- Problema 5: Transformación de Coordenadas ---')
    print('Puntos originales:\n', puntos)
    print('Puntos transformados:\n', puntos_trans)
