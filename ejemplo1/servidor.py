"""
========================================================================
EJEMPLO 1 - SERVIDOR DEL RELOJ BÁSICO CLIENTE-SERVIDOR
========================================================================
Descripción:
    Este servidor TCP envía la hora actual al cliente cada segundo.
    Acepta UNA sola conexión a la vez y mantiene un envío periódico
    mientras el cliente esté conectado.

Funcionamiento:
    1. Crea un socket TCP en el puerto 5000.
    2. Espera la conexión de un cliente (accept).
    3. Una vez conectado, envía la hora cada segundo.
    4. Si el cliente se desconecta, vuelve a esperar uno nuevo.

Autor: Jhony - UNA Puno (Práctica de Sockets TCP/IP)
========================================================================
"""

import socket      # Librería estándar para programación de sockets TCP/IP
import time        # Para pausar el envío cada segundo
from datetime import datetime  # Para obtener la hora del sistema

# ----------------------------------------------------------------------
# Configuración de red del servidor
# ----------------------------------------------------------------------
HOST = "0.0.0.0"   # Escucha en todas las interfaces de red disponibles
PUERTO = 5000      # Puerto TCP de escucha

def iniciar_servidor():
    """Función principal que crea el socket y atiende clientes."""

    # Se crea un socket de tipo TCP (SOCK_STREAM) sobre IPv4 (AF_INET)
    servidor = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    # Permite reutilizar el puerto inmediatamente después de cerrar
    servidor.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

    # Asocia el socket a la dirección IP y el puerto
    servidor.bind((HOST, PUERTO))

    # Pone el socket en modo escucha (cola máxima de 1 cliente)
    servidor.listen(1)
    print(f"[SERVIDOR] Reloj básico iniciado en {HOST}:{PUERTO}")
    print("[SERVIDOR] Esperando conexión de un cliente...\n")

    try:
        while True:
            # accept() bloquea hasta que un cliente se conecta
            cliente, direccion = servidor.accept()
            print(f"[SERVIDOR] Cliente conectado desde {direccion}")

            try:
                # Bucle de envío continuo de la hora
                while True:
                    # Obtenemos la hora actual con formato HH:MM:SS
                    hora_actual = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                    mensaje = f"Hora del servidor: {hora_actual}\n"

                    # send() envía bytes; codificamos la cadena a UTF-8
                    cliente.send(mensaje.encode("utf-8"))

                    # Esperamos un segundo antes del siguiente envío
                    time.sleep(1)

            except (ConnectionResetError, BrokenPipeError):
                # El cliente cerró la conexión inesperadamente
                print(f"[SERVIDOR] Cliente {direccion} desconectado.\n")
            finally:
                cliente.close()

    except KeyboardInterrupt:
        print("\n[SERVIDOR] Servidor detenido por el usuario (Ctrl+C).")
    finally:
        servidor.close()


if __name__ == "__main__":
    iniciar_servidor()
