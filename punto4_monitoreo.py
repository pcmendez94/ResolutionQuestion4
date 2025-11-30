#!/usr/bin/env python3

"""
Script de monitoreo y limpieza de disco
---------------------------------------
- Verifica el uso de cada punto de montaje y alerta si supera un umbral configurable.
- Elimina archivos antiguos en rutas configurables según antigüedad.
"""

import os                                       # Para navegar por directorios y eliminar archivos
import psutil                                   # Para obtener información de discos y particiones
from datetime import datetime, timedelta        # Para calcular la antigüedad de los archivos

porcentaje_umbral = 80                          # Porcentaje de uso para generar alerta
limpiar_rutas = {
    "/tmp": 7,                                  # Archivos mayores a 7 días
    "/var/log/old_logs": 30                     # Archivos mayores a 30 días
}

# Función que revisa cada partición montada y alerta si supera el umbral configurado.
def revisar_uso_disco():
    """Verifica cada partición montada y alerta si supera el umbral"""
    print("=== Verificación de uso de disco ===")
    for particion in psutil.disk_partitions():
        if 'rw' in particion.opts:
            uso = psutil.disk_usage(particion.mountpoint)
            print(f"{particion.mountpoint} -> Uso: {uso.percent}%")
            if uso.percent > porcentaje_umbral:
                print(f"ALERTA: {particion.mountpoint} supera {porcentaje_umbral}% de uso!\n")

# Función que elimina archivos más antiguos que el límite definido en limpiar_rutas.
def eliminar_archivos_antiguos():
    """Elimina archivos antiguos según configuración"""
    print("\n=== Limpieza de archivos antiguos ===")
    ahora = datetime.now()

    for ruta, dias in limpiar_rutas.items():
        if not os.path.exists(ruta):
            continue

        for root, dirs, files in os.walk(ruta):
            for archivo in files:
                file_path = os.path.join(root, archivo)
                file_mtime = datetime.fromtimestamp(os.path.getmtime(file_path))
                if ahora - file_mtime > timedelta(days=dias):
                    try:
                        os.remove(file_path)
                        print(f"Eliminado: {file_path}")
                    except Exception as e:
                        print(f"No se pudo eliminar {file_path}: {e}")

# Ejecución principal
if __name__ == "__main__":
    revisar_uso_disco()
    eliminar_archivos_antiguos()
    print("\n=== Verificación y limpieza completadas ===")
