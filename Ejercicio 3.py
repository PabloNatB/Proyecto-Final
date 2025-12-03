#Instalación de librerias para graficar
import numpy as np
import matplotlib.pyplot as plt

#problema (las columnas representan el producto actual "j", y las filas represnetan el producto al que cambian "i")
P = np.array([
    [0.65, 0.05, 0.05],
    [0.25, 0.90, 0.10],
    [0.10, 0.05, 0.85]
])

#Numero de meses a simular 50 >= n >= 1
n_meses = 50

#Función para no repetir el codigo en las dos condiciones
def simular_mercado(estado_inicial, nombre_caso):
    
    #lista para ir guardando la evolucion de cada mes
    historial = [estado_inicial]
    estado_actual = estado_inicial
    
    #ciclo para calcular los siguientes meses
    for n in range(n_meses):
        #multiplicacion de matrices
        siguiente_estado = P @ estado_actual
        
        #agregar el resultado a la lista
        historial.append(siguiente_estado)
        
        #actualizacion del estado actual para la siguiente pasada
        estado_actual = siguiente_estado
        
    #paso la lista a arreglo y cambio filas por columnas para graficar
    datos_grafica = np.array(historial).T
    
    #Configuracion grafica de la libreria
    plt.figure(figsize=(10, 6))
    plt.plot(datos_grafica[0], label='Producto 1', marker='.')
    plt.plot(datos_grafica[1], label='Producto 2', marker='.')
    plt.plot(datos_grafica[2], label='Producto 3', marker='.')
    plt.title('Simulacion: ' + nombre_caso)
    plt.xlabel('Meses (n)')
    plt.ylabel('Numero de consumidores')
    plt.legend()
    plt.grid(True)
    plt.show()

    #imprimir resultados
    print("Resultados finales para el " + nombre_caso)
    print(estado_actual)
    print("---------------------------------")

#Valores
xa = np.array([10000, 10000, 10000])
simular_mercado(xa, "caso A")

xb = np.array([0, 30000, 0])
simular_mercado(xb, "caso B")