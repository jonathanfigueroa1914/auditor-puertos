import socket
from datetime import datetime

HOST = "127.0.0.1"  # Tu propia computadora

# Puerto: (servicio, nivel de riesgo)
PUERTOS = {
    21: ("FTP", "ALTO"),
    22: ("SSH", "MEDIO"),
    23: ("Telnet", "ALTO"),
    80: ("HTTP", "BAJO"),
    443: ("HTTPS", "BAJO"),
    445: ("SMB", "ALTO"),
    3389: ("RDP", "ALTO"),
    8000: ("HTTP de prueba", "BAJO"),
}

ARCHIVO_REPORTE = "auditoria.txt"

def puerto_abierto(host, puerto):
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.settimeout(0.5)
        return s.connect_ex((host, puerto)) == 0

def auditar():
    momento = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    lineas = [f"Auditoría de {HOST} - {momento}"]

    for puerto, (servicio, riesgo) in PUERTOS.items():
        if puerto_abierto(HOST, puerto):
            lineas.append(f"Puerto {puerto} ({servicio}): ABIERTO - riesgo {riesgo}")

    if len(lineas) == 1:
        lineas.append("Ningún puerto de la lista está abierto.")

    texto = "\n".join(lineas)
    print(texto)

    with open(ARCHIVO_REPORTE, "a", encoding="utf-8") as f:
        f.write(texto + "\n\n")

if __name__ == "__main__":
    auditar()