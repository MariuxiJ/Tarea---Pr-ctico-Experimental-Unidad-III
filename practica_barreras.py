import threading
#Creamos una barrera para sincronizar dos hilos
barrera = threading.Barrier(2) # Espera a 2 hilos [cite: 44]

def tarea():
    print("Hilo iniciado")
    barrera.wait() # Punto de sincronización [cite: 49]
    print("Hilo continuando")
#creamos 2 hilos que ejecurtaran una misma tarea
hilo1 = threading.Thread(target=tarea)
hilo2 = threading.Thread(target=tarea)

hilo1.start()
hilo2.start() 
#esperamos a que ambos terminen
hilo1.join()
hilo2.join()

print("Programa terminado")