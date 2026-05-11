"""
========================================================================
EJEMPLO 3 - SERVIDOR DEL RELOJ CON INTERFAZ GRÁFICA (TKINTER)
========================================================================
Descripción:
    Este servidor envía la hora actual en formato JSON al cliente
    gráfico. El JSON incluye la hora, fecha y día de la semana, lo
    que permite al cliente mostrarlos en distintos widgets.

Funcionamiento:
    1. Se abre el socket en el puerto 5002.
    2. Para cada cliente conectado se lanza un hilo.
    3. Cada segundo se envía un objeto JSON con: hora, fecha y día.

Autor: Jhony - UNA Puno (Práctica de Sockets TCP/IP)
========================================================================
"""

import socket
import threading
import time
import json
import locale
from datetime import datetime

# Intentamos configurar el idioma a español para los nombres de los días.
# Si el sistema no lo tiene instalado, se mantiene el idioma por defecto.
try:
    locale.setlocale(locale.LC_TIME, "es_ES.UTF-8")
except locale.Error:
    try:
        locale.setlocale(locale.LC_TIME, "Spanish_Spain.1252")  # Windows
    except locale.Error:
        pass  # Se queda en inglés si no está disponible

HOST = "0.0.0.0"
PUERTO = 5002


def atender_cliente(cliente, direccion):
    """Envía periódicamente un JSON con la hora completa al cliente."""
    print(f"[+] Cliente GUI conectado desde {direccion}")
    try:
        while True:
            ahora = datetime.now()

            # Construimos un diccionario con varios campos útiles
            datos = {
                "hora": ahora.strftime("%H:%M:%S"),
                "fecha": ahora.strftime("%d/%m/%Y"),
                "dia": ahora.strftime("%A").capitalize(),  # Lunes, Martes...
            }

            # Convertimos el diccionario a JSON y le agregamos un salto de línea
            # como delimitador para que el cliente sepa dónde termina el mensaje
            mensaje = json.dumps(datos) + "\n"
            cliente.send(mensaje.encode("utf-8"))
            time.sleep(1)

    except (ConnectionResetError, BrokenPipeError, OSError):
        pass
    finally:
        print(f"[-] Cliente GUI desconectado: {direccion}")
        cliente.close()


def iniciar_servidor():
    servidor = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    servidor.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    servidor.bind((HOST, PUERTO))
    servidor.listen(5)
    print(f"[SERVIDOR GUI] Iniciado en {HOST}:{PUERTO}")
    print("[SERVIDOR GUI] Esperando clientes gráficos...\n")

    try:
        while True:
            cliente, direccion = servidor.accept()
            hilo = threading.Thread(
                target=atender_cliente,
                args=(cliente, direccion),
                daemon=True,
            )
            hilo.start()
    except KeyboardInterrupt:
        print("\n[SERVIDOR GUI] Detenido por el usuario.")
    finally:
        servidor.close()


if __name__ == "__main__":
    iniciar_servidor()
