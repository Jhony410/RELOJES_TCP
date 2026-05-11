"""
========================================================================
EJEMPLO 4 - CLIENTE DE SINCRONIZACIÓN DE HORA (TIPO NTP SIMPLIFICADO)
========================================================================
Descripción:
    Este cliente se conecta al servidor de sincronización y, cada
    cierto intervalo, solicita la hora oficial. Aplica el algoritmo
    de Cristian para estimar y corregir el desfase (offset) entre
    su reloj local y el del servidor.

Cómo probar la sincronización:
    1. Cambie la hora local de su PC (atrasarla o adelantarla 1 min).
    2. Ejecute el cliente: verá cómo detecta el desfase y se corrige.

Autor: Jhony - UNA Puno (Práctica de Sockets TCP/IP)
========================================================================
"""

import socket
import time
from datetime import datetime

HOST = "127.0.0.1"
PUERTO = 5003

# Cuántas veces se sincronizará antes de cerrar (None = infinito)
NUMERO_SINCRONIZACIONES = 10
INTERVALO_SEGUNDOS = 3   # Tiempo entre cada sincronización


def sincronizar(cliente):
    """
    Realiza una sincronización con el servidor usando el algoritmo
    de Cristian. Devuelve el offset (diferencia) en segundos.
    """
    # T1: hora local antes de enviar la petición
    t1 = time.time()

    cliente.send(b"SYNC_REQUEST")
    respuesta = cliente.recv(1024).decode("utf-8").strip()

    # T2: hora local al recibir la respuesta
    t2 = time.time()

    # Verificamos que la respuesta sea válida
    partes = respuesta.split("|")
    if len(partes) < 3 or partes[0] != "SYNC_RESPONSE":
        print(f"[ERROR] Respuesta inesperada: {respuesta}")
        return None

    # Hora del servidor en formato UNIX
    timestamp_servidor = float(partes[1])
    hora_legible_servidor = partes[2]

    # ALGORITMO DE CRISTIAN:
    # Estimamos la latencia como la mitad del tiempo total ida-y-vuelta (RTT)
    rtt = t2 - t1                       # Round Trip Time
    latencia_estimada = rtt / 2

    # La hora "real" del servidor cuando llega al cliente
    hora_corregida = timestamp_servidor + latencia_estimada

    # Diferencia entre el reloj del servidor y el reloj local
    offset = hora_corregida - t2

    # Mostramos el resultado de la sincronización
    hora_local_str = datetime.fromtimestamp(t2).strftime("%H:%M:%S.%f")[:-3]
    hora_corregida_str = datetime.fromtimestamp(hora_corregida).strftime(
        "%H:%M:%S.%f"
    )[:-3]

    print(f"  Hora local      : {hora_local_str}")
    print(f"  Hora servidor   : {hora_legible_servidor}")
    print(f"  Hora corregida  : {hora_corregida_str}")
    print(f"  RTT             : {rtt * 1000:.2f} ms")
    print(f"  Offset (desfase): {offset * 1000:+.2f} ms")

    # Interpretación del offset
    if abs(offset) < 0.05:
        print("  Estado          : ✓ Reloj sincronizado")
    elif offset > 0:
        print("  Estado          : ⚠ Reloj local ATRASADO")
    else:
        print("  Estado          : ⚠ Reloj local ADELANTADO")

    return offset


def iniciar_cliente():
    """Cliente que sincroniza repetidamente con el servidor."""

    cliente = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    try:
        cliente.connect((HOST, PUERTO))
        print("=" * 60)
        print("   CLIENTE DE SINCRONIZACIÓN DE HORA")
        print("=" * 60)
        print(f"Conectado al servidor {HOST}:{PUERTO}\n")

        # Bucle de sincronizaciones
        for i in range(1, NUMERO_SINCRONIZACIONES + 1):
            print(f"--- Sincronización #{i} ---")
            sincronizar(cliente)
            print()

            # Esperamos antes de la siguiente sincronización
            if i < NUMERO_SINCRONIZACIONES:
                time.sleep(INTERVALO_SEGUNDOS)

        # Avisamos al servidor que terminamos
        cliente.send(b"EXIT")
        print("[CLIENTE] Sincronización finalizada.")

    except ConnectionRefusedError:
        print("[ERROR] No se pudo conectar al servidor de sincronización.")
    except KeyboardInterrupt:
        print("\n[CLIENTE] Detenido por el usuario.")
    finally:
        cliente.close()


if __name__ == "__main__":
    iniciar_cliente()
