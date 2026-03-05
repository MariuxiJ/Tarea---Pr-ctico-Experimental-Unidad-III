import threading
import time
# creamos un objeto evento
evento = threading.Event()
# Función que espera a que se active el evento
def esperar_evento():
    print("Esperando al evento...")
    evento.wait() # Se detiene hasta recibir la señal [cite: 68]
    print("¡El evento ha sido activado!")

# Función que activa el evento después de un cierto tiempo
def activar_evento():
    print("Esperando 5 segundos antes de activar el evento...")
    time.sleep(5) # Simula espera [cite: 78]
    evento.set() # Activa la señal [cite: 80]
    print("El evento ha sido activado después de 5 segundos")
# Creamos dos hilos que ejecutarán las funciones
hilo1 = threading.Thread(target=esperar_evento)
hilo2 = threading.Thread(target=activar_evento)
# Iniciamos los hilos
hilo1.start()
hilo2.start()
# Esperamos a que ambos hilos terminen
hilo1.join()
hilo2.join()

print("Programa terminado")