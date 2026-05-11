"""
========================================================================
EJEMPLO 2 - SERVIDOR DEL RELOJ CON MÚLTIPLES CLIENTES
========================================================================
Descripción:
    Este servidor TCP permite que VARIOS clientes se conecten al mismo
    tiempo y reciban la hora en tiempo real. Para ello se utiliza el
    módulo "threading", creando un hilo dedicado a cada cliente.

Funcionamiento:
    1. El servidor escucha en el puerto 5001.
    2. Cada vez que un cliente se conecta, se lanza un nuevo hilo
       que se encarga de enviarle la hora cada segundo.
    3. Esto permite N clientes concurrentes sin bloqueo.

Diferencias con el Ejemplo 1:
    - Soporte para múltiples clientes simultáneos.
    - Uso de hilos (threading) para concurrencia.
    - Lleva un contador de clientes conectados.

Autor: Jhony - UNA Puno (Práctica de Sockets TCP/IP)
========================================================================
"""

import socket
import threading            # Para manejar múltiples clientes en paralelo
import time
from datetime import datetime

# ----------------------------------------------------------------------
# Configuración del servidor
# ----------------------------------------------------------------------
HOST = "0.0.0.0"
PUERTO = 5001

# Variable global protegida por un lock para contar clientes activos
clientes_activos = 0
lock = threading.Lock()  # Evita condiciones de carrera al modificar el contador


def atender_cliente(cliente, direccion):
    """
    Función que se ejecuta en un hilo independiente para cada cliente.
    Envía la hora cada segundo hasta que el cliente se desconecte.
    """
    global clientes_activos

    # Incrementamos el contador de forma segura
    with lock:
        clientes_activos += 1
        print(f"[+] Cliente conectado: {direccion} | Total: {clientes_activos}")

    try:
        while True:
            hora_actual = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            mensaje = f"[Servidor] Hora actual: {hora_actual}\n"

            # Enviamos el mensaje codificado a UTF-8
            cliente.send(mensaje.encode("utf-8"))
            time.sleep(1)

    except (ConnectionResetError, BrokenPipeError, OSError):
        # El cliente se desconectó
        pass
    finally:
        with lock:
            clientes_activos -= 1
            print(f"[-] Cliente desconectado: {direccion} | Total: {clientes_activos}")
        cliente.close()


def iniciar_servidor():
    """Crea el socket y acepta conexiones en bucle creando hilos."""

    servidor = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    servidor.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    servidor.bind((HOST, PUERTO))

    # listen(5) permite hasta 5 conexiones pendientes en cola
    servidor.listen(5)
    print(f"[SERVIDOR] Reloj multicliente iniciado en {HOST}:{PUERTO}")
    print("[SERVIDOR] Esperando conexiones...\n")

    try:
        while True:
            # Aceptamos un nuevo cliente
            cliente, direccion = servidor.accept()

            # Creamos un hilo para atender a ese cliente
            hilo = threading.Thread(
                target=atender_cliente,
                args=(cliente, direccion),
                daemon=True   # daemon=True permite cerrar el programa con Ctrl+C
            )
            hilo.start()

    except KeyboardInterrupt:
        print("\n[SERVIDOR] Servidor detenido por el usuario.")
    finally:
        servidor.close()


if __name__ == "__main__":
    iniciar_servidor()
