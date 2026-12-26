# Auditor de puertos

Script en Python que revisa qué puertos de un equipo están abiertos y marca los de mayor riesgo, como Telnet, SMB o RDP.

## Cómo usarlo
1. Cambia `HOST` en `auditor.py` por la IP del equipo que vayas a revisar. Usa solo equipos de tu propiedad o con permiso.
2. Ejecuta: `python auditor.py`
3. El reporte se guarda en `auditoria.txt`.

## Ejemplo de salida
<img width="1131" height="737" alt="image" src="https://github.com/user-attachments/assets/ae2576e4-5b2b-4d1a-9d73-3d957d7c66a1" />
<img width="1138" height="717" alt="image" src="https://github.com/user-attachments/assets/7ebc5ae9-21ce-46d6-bd9e-dfd5eac2ddf5" />
<img width="1194" height="733" alt="image" src="https://github.com/user-attachments/assets/8bd3e77c-a8ec-4f28-85a9-3610583e5486" />


## Tecnologías
- Python 3
- Módulo: socket, datetime
