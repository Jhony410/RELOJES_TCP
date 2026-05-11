# Relojes Digitales mediante Sockets TCP/IP

Práctica de programación de redes — Universidad Nacional del Altiplano (Puno)
Cuatro ejemplos de relojes digitales con comunicación cliente-servidor sobre la pila TCP/IP.

## Requisitos

- Python 3.10 o superior (la librería `tkinter` viene incluida en la mayoría de instalaciones).
- En Linux puede ser necesario instalar Tkinter:  `sudo apt install python3-tk`

## Estructura del proyecto

```
relojes_tcp/
├── Informe_Relojes_TCP_IP.docx     ← Informe técnico completo (Word)
├── capturas/                        ← Capturas usadas en el informe
│   ├── captura_ejemplo1.png
│   ├── captura_ejemplo2.png
│   ├── captura_ejemplo3.png
│   └── captura_ejemplo4.png
├── ejemplo1/                        ← Reloj básico cliente-servidor
│   ├── servidor.py
│   └── cliente.py
├── ejemplo2/                        ← Reloj con múltiples clientes
│   ├── servidor.py
│   └── cliente.py
├── ejemplo3/                        ← Reloj con interfaz gráfica (Tkinter)
│   ├── servidor.py
│   └── cliente_gui.py
└── ejemplo4/                        ← Sincronización de hora (NTP simplificado)
    ├── servidor.py
    └── cliente.py
```

## Cómo ejecutar cada ejemplo

Para todos los ejemplos: abrir DOS terminales, una para el servidor y otra
(o varias) para el o los clientes. Iniciar primero el servidor.

### Ejemplo 1 — Reloj básico (puerto 5000)
```bash
# Terminal 1
cd ejemplo1 && python3 servidor.py

# Terminal 2
cd ejemplo1 && python3 cliente.py
```

### Ejemplo 2 — Múltiples clientes (puerto 5001)
```bash
# Terminal 1
cd ejemplo2 && python3 servidor.py

# Terminales 2, 3, 4... (cada terminal es un cliente independiente)
cd ejemplo2 && python3 cliente.py
```

### Ejemplo 3 — Interfaz gráfica con Tkinter (puerto 5002)
```bash
# Terminal 1
cd ejemplo3 && python3 servidor.py

# Terminal 2 (abre ventana gráfica)
cd ejemplo3 && python3 cliente_gui.py
```

### Ejemplo 4 — Sincronización tipo NTP (puerto 5003)
```bash
# Terminal 1
cd ejemplo4 && python3 servidor.py

# Terminal 2
cd ejemplo4 && python3 cliente.py
```

## Pruebas en red real

Para ejecutar entre dos PCs reales (no localhost):

1. En el PC que actuará como servidor, ejecutar el servidor.
2. Averiguar la IP de ese PC con `ip a` (Linux) o `ipconfig` (Windows).
3. En el PC cliente, editar `cliente.py` y reemplazar `HOST = "127.0.0.1"`
   por la IP del servidor.
4. Asegurarse de que el firewall permita el puerto correspondiente.

## Detener los servidores

En cualquier momento se puede pulsar `Ctrl+C` para cerrar los servidores y clientes.

---

**Autor:** Jhony — UNA Puno  
**Curso:** Programación de Redes / Sistemas Distribuidos  
**Fecha:** Mayo 2026
