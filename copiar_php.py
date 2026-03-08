import os
import shutil

# Ruta de la carpeta donde están los archivos PHP
origen = "C:/shopfx/origen"

# Ruta de la carpeta que simula la ubicación remota
destino = "C:/shopfx/remoto"

# Crear carpeta destino si no existe
if not os.path.exists(destino):
    os.makedirs(destino)

# Recorrer archivos de la carpeta origen
for archivo in os.listdir(origen):
    
    if archivo.endswith(".php"):
        
        ruta_origen = os.path.join(origen, archivo)
        
        # Nuevo nombre del archivo
        nuevo_nombre = "backup_" + archivo
        
        ruta_destino = os.path.join(destino, nuevo_nombre)
        
        # Copiar archivo con nuevo nombre
        shutil.copy(ruta_origen, ruta_destino)
        
        print(f"Archivo {archivo} copiado como {nuevo_nombre}")

print("Proceso finalizado.")