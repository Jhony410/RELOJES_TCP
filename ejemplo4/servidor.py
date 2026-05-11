"""
========================================================================
EJEMPLO 4 - SERVIDOR DE SINCRONIZACIÓN DE HORA (TIPO NTP SIMPLIFICADO)
========================================================================
Descripción:
    Este servidor implementa un protocolo simple de sincronización de
    hora similar al NTP (Network Time Protocol). En lugar de enviar
    la hora continuamente, RESPONDE a las peticiones del cliente con
    una marca de tiempo precisa (timestamp UNIX).

Algoritmo de sincronización (Cristian's Algorithm):
    1. El cliente registra T1 (su hora antes de pedir).
    2. Envía la petición al servidor.
    3. El servidor responde con su hora actual T_S.
    4. El cliente registra T2 (su hora al recibir la respuesta).
    5. Latencia estimada = (T2 - T1) / 2
    6. Hora corregida = T_S + Latencia
    7. Diferencia (offset) = Hora_corregida - hora_local_del_cliente

Protocolo (texto simple separado por '|'):
    Cliente -> Servidor : "SYNC_REQUEST"
    Servidor -> Cliente : "SYNC_RESPONSE|<timestamp>|<hora_legible>"

Autor: Jhony - UNA Puno (Práctica de Sockets TCP/IP)
========================================================================
"""

import socket
import threading
import time
from datetime import datetime

HOST = "0.0.0.0"
PUERTO = 5003


def atender_cliente(cliente, direccion):
    """
    Atiende solicitudes de sincronización de un cliente.
    Cada vez que recibe 'SYNC_REQUEST', responde con su hora actual.
    """
    print(f"[+] Equipo conectado para sincronización: {direccion}")

    try:
        while True:
            # Recibimos la petición del cliente
            datos = cliente.recv(1024)
            if not datos:
                break

            peticion = datos.decode("utf-8").strip()

            if peticion == "SYNC_REQUEST":
                # Capturamos la hora EXACTA en el momento de la respuesta
                timestamp_servidor = time.time()  # Hora UNIX (float, alta precisión)
                hora_legible = datetime.fromtimestamp(
                    timestamp_servidor
                ).strftime("%Y-%m-%d %H:%M:%S.%f")[:-3]  # Hasta milisegundos

                respuesta = f"SYNC_RESPONSE|{timestamp_servidor}|{hora_legible}\n"
                cliente.send(respuesta.encode("utf-8"))

                print(f"   -> Sincronización enviada a {direccion}: {hora_legible}")

            elif peticion == "EXIT":
                # El cliente terminó la sincronización
                break
            else:
                # Petición no reconocida
                cliente.send(b"ERROR|Peticion desconocida\n")

    except (ConnectionResetError, BrokenPipeError, OSError):
        pass
    finally:
        print(f"[-] Equipo desconectado: {direccion}")
        cliente.close()


def iniciar_servidor():
    servidor = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    servidor.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    servidor.bind((HOST, PUERTO))
    servidor.listen(10)

    print("=" * 60)
    print("   SERVIDOR DE SINCRONIZACIÓN DE HORA (NTP SIMPLIFICADO)")
    print("=" * 60)
    print(f"[SERVIDOR] Escuchando en {HOST}:{PUERTO}")
    print("[SERVIDOR] Esperando peticiones de sincronización...\n")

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
        print("\n[SERVIDOR] Detenido por el usuario.")
    finally:
        servidor.close()


if __name__ == "__main__":
    iniciar_servidor()
