"""
========================================================================
EJEMPLO 2 - CLIENTE DEL RELOJ CON MÚLTIPLES CONEXIONES
========================================================================
Descripción:
    Cliente TCP que se conecta al servidor multicliente y muestra
    la hora recibida. Pueden ejecutarse varias instancias de este
    cliente al mismo tiempo y todas recibirán la hora simultáneamente.

Cómo probar:
    Abrir varias terminales y ejecutar este script en cada una.
    Todas las terminales mostrarán la hora actualizada cada segundo.

Autor: Jhony - UNA Puno (Práctica de Sockets TCP/IP)
========================================================================
"""

import socket
import os  # Para obtener el ID del proceso (identifica cada cliente)

HOST = "127.0.0.1"
PUERTO = 5001


def iniciar_cliente():
    """Conecta con el servidor multicliente y muestra la hora recibida."""

    cliente = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    try:
        cliente.connect((HOST, PUERTO))
        print(f"[CLIENTE PID={os.getpid()}] Conectado a {HOST}:{PUERTO}")
        print("[CLIENTE] Recibiendo la hora del servidor...\n")

        while True:
            datos = cliente.recv(1024)
            if not datos:
                print("[CLIENTE] El servidor cerró la conexión.")
                break

            mensaje = datos.decode("utf-8").strip()
            # Mostramos el PID para distinguir entre clientes
            print(f"[PID {os.getpid()}] {mensaje}")

    except ConnectionRefusedError:
        print("[ERROR] No se pudo conectar. ¿Está el servidor activo?")
    except KeyboardInterrupt:
        print("\n[CLIENTE] Cerrando conexión...")
    finally:
        cliente.close()


if __name__ == "__main__":
    iniciar_cliente()
