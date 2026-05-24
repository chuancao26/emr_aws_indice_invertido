#!/usr/bin/env python3
import os
import re

def construir_indice_invertido():
    
    carpeta_libros = "libros"
    indice_invertido = {}
    
    if not os.path.exists(carpeta_libros):
        print(f"Error: La carpeta '{carpeta_libros}' no existe. Ejecuta primero tu descarga de libros.")
        return
        
    archivos = [f for f in os.listdir(carpeta_libros) if f.endswith('.txt')]
    
    if not archivos:
        print(f"No se encontraron archivos .txt dentro de la carpeta '{carpeta_libros}'.")
        return

    print(f"Procesando {len(archivos)} libros encontrados")

    for nombre_archivo in archivos:
        ruta_completa = os.path.join(carpeta_libros, nombre_archivo)
        
        with open(ruta_completa, 'r', encoding='utf-8', errors='ignore') as f:
            for linea in f:
                linea = linea.strip().lower()
                palabras = re.findall(r'\b\w+\b', linea)
                
                for palabra in palabras:
                    if palabra not in indice_invertido:
                        indice_invertido[palabra] = set()
                    
                    indice_invertido[palabra].add(nombre_archivo)

    archivo_salida = "resultado_indice_invertido.txt"
    
    with open(archivo_salida, 'w', encoding='utf-8') as out:
        for palabra in sorted(indice_invertido.keys()):
            libros_asociados = sorted(list(indice_invertido[palabra]))

            libros_str = ", ".join(libros_asociados)

            out.write(f"{palabra}\t[{libros_str}]\n")


if __name__ == "__main__":
    construir_indice_invertido()
