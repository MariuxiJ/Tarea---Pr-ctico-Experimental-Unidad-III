import threading

# Definimos una variable global compartida
contador_global = 0
# Creamos un objeto mutex
mutex = threading.Lock()
# Función que incrementa el contador de forma segura
def incrementar():
    global contador_global
    # Adquirimos el mutex para bloquear el recurso
    mutex.acquire()
    try:
        # Sección crítica
        contador_global += 1
    finally:
        # Liberamos el mutex siempre
        mutex.release()

def tarea():
    for _ in range(100000):
        incrementar()

# Creamos hilos
hilo1 = threading.Thread(target=tarea)
hilo2 = threading.Thread(target=tarea)

# Iniciamos y esperamos
hilo1.start()
hilo2.start()
hilo1.join()
hilo2.join()
print("El valor final del contador global es:", contador_global)