"""
========================================================================
EJEMPLO 1 - CLIENTE DEL RELOJ BÁSICO CLIENTE-SERVIDOR
========================================================================
Descripción:
    Este cliente TCP se conecta al servidor del reloj y muestra
    en consola cada hora recibida en tiempo real.

Funcionamiento:
    1. Se conecta al servidor en la IP y puerto configurados.
    2. Recibe los mensajes de hora enviados por el servidor.
    3. Muestra cada mensaje en la terminal hasta que el usuario
       presione Ctrl+C o se cierre la conexión.

Autor: Jhony - UNA Puno (Práctica de Sockets TCP/IP)
========================================================================
"""

import socket  # Librería estándar para sockets TCP/IP

# ----------------------------------------------------------------------
# Configuración de la conexión al servidor
# ----------------------------------------------------------------------
HOST = "127.0.0.1"   # Dirección IP del servidor (localhost para pruebas)
PUERTO = 5000        # Puerto TCP donde escucha el servidor

def iniciar_cliente():
    """Conecta al servidor y muestra la hora recibida en tiempo real."""

    # Creamos un socket TCP sobre IPv4
    cliente = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    try:
        # Establecemos la conexión con el servidor
        cliente.connect((HOST, PUERTO))
        print(f"[CLIENTE] Conectado al servidor {HOST}:{PUERTO}")
        print("[CLIENTE] Recibiendo hora en tiempo real (Ctrl+C para salir)\n")

        # Bucle de recepción continua
        while True:
            # recv() bloquea hasta que llegan datos (máximo 1024 bytes)
            datos = cliente.recv(1024)

            # Si no recibimos datos, el servidor cerró la conexión
            if not datos:
                print("[CLIENTE] El servidor cerró la conexión.")
                break

            # Decodificamos los bytes recibidos a texto
            mensaje = datos.decode("utf-8").strip()
            print(f">> {mensaje}")

    except ConnectionRefusedError:
        print("[ERROR] No se pudo conectar. ¿Está el servidor en ejecución?")
    except KeyboardInterrupt:
        print("\n[CLIENTE] Conexión cerrada por el usuario.")
    finally:
        cliente.close()


if __name__ == "__main__":
    iniciar_cliente()
