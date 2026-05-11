"""
========================================================================
EJEMPLO 3 - CLIENTE DEL RELOJ CON INTERFAZ GRÁFICA (TKINTER)
========================================================================
Descripción:
    Cliente con interfaz gráfica creada con Tkinter. Muestra de forma
    visual la hora, la fecha y el día de la semana enviados por el
    servidor a través del socket TCP/IP.

Arquitectura:
    - El hilo principal ejecuta la interfaz gráfica (mainloop).
    - Un hilo secundario recibe los mensajes JSON del socket y
      actualiza variables de Tkinter (StringVar).
    - Tkinter detecta el cambio y refresca los Labels automáticamente.

Autor: Jhony - UNA Puno (Práctica de Sockets TCP/IP)
========================================================================
"""

import socket
import threading
import json
import tkinter as tk
from tkinter import messagebox

HOST = "127.0.0.1"
PUERTO = 5002


class RelojGUI:
    """Clase que encapsula la interfaz gráfica y la conexión al servidor."""

    def __init__(self, ventana):
        self.ventana = ventana
        self.ventana.title("Reloj Digital TCP/IP - UNA Puno")
        self.ventana.geometry("450x280")
        self.ventana.configure(bg="#0d1b2a")
        self.ventana.resizable(False, False)

        # Variables de Tkinter que se enlazan a los Labels.
        # Cuando se modifican, los Labels se actualizan solos.
        self.var_hora = tk.StringVar(value="--:--:--")
        self.var_fecha = tk.StringVar(value="--/--/----")
        self.var_dia = tk.StringVar(value="Esperando datos...")
        self.var_estado = tk.StringVar(value="● Desconectado")

        self._construir_interfaz()

        # Iniciamos un hilo para recibir datos del servidor sin
        # bloquear la interfaz gráfica.
        self.socket_cliente = None
        self.activo = True
        threading.Thread(target=self._recibir_datos, daemon=True).start()

        # Detecta cuando el usuario cierra la ventana
        self.ventana.protocol("WM_DELETE_WINDOW", self._cerrar)

    def _construir_interfaz(self):
        """Crea todos los widgets gráficos."""

        # Título principal
        tk.Label(
            self.ventana,
            text="RELOJ DIGITAL TCP/IP",
            font=("Arial", 14, "bold"),
            fg="#90e0ef",
            bg="#0d1b2a",
        ).pack(pady=(15, 5))

        # Día de la semana
        tk.Label(
            self.ventana,
            textvariable=self.var_dia,
            font=("Arial", 16),
            fg="#caf0f8",
            bg="#0d1b2a",
        ).pack()

        # Hora (elemento principal, fuente grande)
        tk.Label(
            self.ventana,
            textvariable=self.var_hora,
            font=("Consolas", 56, "bold"),
            fg="#00f5d4",
            bg="#0d1b2a",
        ).pack(pady=10)

        # Fecha
        tk.Label(
            self.ventana,
            textvariable=self.var_fecha,
            font=("Arial", 14),
            fg="#caf0f8",
            bg="#0d1b2a",
        ).pack()

        # Estado de conexión (parte inferior)
        tk.Label(
            self.ventana,
            textvariable=self.var_estado,
            font=("Arial", 10),
            fg="#ef476f",
            bg="#0d1b2a",
        ).pack(side="bottom", pady=10)

    def _recibir_datos(self):
        """
        Hilo que conecta al servidor y recibe los JSON con la hora.
        Se ejecuta en paralelo a la interfaz gráfica.
        """
        try:
            self.socket_cliente = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            self.socket_cliente.connect((HOST, PUERTO))
            self.var_estado.set("● Conectado al servidor")
            self.ventana.children["!label4"].configure(fg="#06d6a0")

            # Buffer para acumular bytes hasta encontrar un mensaje completo
            buffer = ""

            while self.activo:
                datos = self.socket_cliente.recv(1024)
                if not datos:
                    break

                buffer += datos.decode("utf-8")

                # Procesamos todos los mensajes completos del buffer.
                # El servidor separa cada mensaje JSON con un salto de línea.
                while "\n" in buffer:
                    linea, buffer = buffer.split("\n", 1)
                    if linea.strip():
                        info = json.loads(linea)
                        # Actualizamos las variables (Tkinter refresca solo)
                        self.var_hora.set(info["hora"])
                        self.var_fecha.set(info["fecha"])
                        self.var_dia.set(info["dia"])

        except ConnectionRefusedError:
            messagebox.showerror(
                "Error de conexión",
                f"No se pudo conectar al servidor en {HOST}:{PUERTO}.\n"
                "Verifique que el servidor esté en ejecución.",
            )
            self.var_estado.set("● Sin conexión")
        except Exception as e:
            if self.activo:
                print(f"[ERROR] {e}")
                self.var_estado.set("● Conexión perdida")

    def _cerrar(self):
        """Cierra la ventana y libera el socket."""
        self.activo = False
        if self.socket_cliente:
            try:
                self.socket_cliente.close()
            except Exception:
                pass
        self.ventana.destroy()


if __name__ == "__main__":
    ventana = tk.Tk()
    app = RelojGUI(ventana)
    ventana.mainloop()
