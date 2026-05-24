#!/usr/bin/env python3
import os
import time
import urllib.request

LIBROS = {
    "1342": "orgullo_y_prejuicio.txt",
    "11": "alicia_en_el_pais_de_las_maravillas.txt",
    "84": "frankenstein.txt",
    "98": "historia_de_dos_ciudades.txt",
    "2701": "moby_dick.txt",
    "145": "en_el_medio_de_la_noche_comedia.txt",
    "1250": "antonio_y_cleopatra.txt",
    "1661": "las_aventuras_de_sherlock_holmes.txt",
    "2600": "guerra_y_paz.txt",
    "5200": "metamorfosis.txt",
    "1232": "el_principe.txt",
    "174": "el_retrato_de_dorian_gray.txt",
    "345": "dracula.txt",
    "205": "walden.txt",
    "76": "huckleberry_finn.txt",
    "120": "treasure_island.txt",
    "1952": "el_papel_tapiz_amarillo.txt",
    "1080": "el_cuervo_y_otros_poemas.txt",
    "219": "el_corazon_del_delator.txt",
    "1400": "grandes_esperanzas.txt"
}

def descargar_dataset():
    carpeta_destino = "libros"
    
    if not os.path.exists(carpeta_destino):
        os.makedirs(carpeta_destino)
        print(f"Carpeta '{carpeta_destino}' creada.")

    print(f"Iniciando la descarga de {len(LIBROS)} libros...\n")

    for index, (gutenberg_id, nombre_archivo) in enumerate(LIBROS.items(), 1):
        ruta_final = os.path.join(carpeta_destino, nombre_archivo)
        
        url = f"https://www.gutenberg.org/files/{gutenberg_id}/{gutenberg_id}-0.txt"
        
        url_alternativa = f"https://www.gutenberg.org/cache/epub/{gutenberg_id}/pg{gutenberg_id}.txt"

        print(f"[{index}/{len(LIBROS)}] Descargando {nombre_archivo} (ID: {gutenberg_id})...")
        
        try:
            req = urllib.request.Request(
                url, 
                headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'}
            )
            
            try:
                with urllib.request.urlopen(req) as response, open(ruta_final, 'wb') as out_file:
                    out_file.write(response.read())
            except Exception:
                req_alt = urllib.request.Request(
                    url_alternativa, 
                    headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'}
                )
                with urllib.request.urlopen(req_alt) as response, open(ruta_final, 'wb') as out_file:
                    out_file.write(response.read())
                    
            print(f" Guardado exitosamente.")
            
            time.sleep(1)
            
        except Exception as e:
            print(f" Error al descargar ID {gutenberg_id}: {e}")

    print("\n¡Proceso de descarga finalizado!")

if __name__ == "__main__":
    descargar_dataset()
