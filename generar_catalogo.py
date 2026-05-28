import csv
import numpy as np
from pathlib import Path
from astropy.io import fits
from tqdm import tqdm 

# Localización de las rutas de los archivos
ruta = Path(r"C:\Users\mario\OneDrive\Escritorio\practicas_python")
archivo_salida = ruta / "catalogo_estrellas_general.csv"

archivos_fits = list(ruta.rglob("*.fits"))
# archivos_fits=archivos_fits[:1000] # Por si se quiere hacer una prueba con x archivos en lugar de todos los disponibles
datos_estrellas = []

for archivo in tqdm(archivos_fits, desc="Procesando .fits", unit=" archivos"):
    
    nombre_carpeta = archivo.parent.name.lower()
    if "ccd1" in nombre_carpeta:
        tipo = "Azul"
    elif "ccd2" in nombre_carpeta:
        tipo = "Rojo"
    else:
        tipo = "N/A"


    partes_nombre = archivo.name.split('.')
    if len(partes_nombre) >= 3:
        nombre_estrella = partes_nombre[0]    # El nombre lo prinero
        fibra = partes_nombre[-2]             # La fibra lo último
        campo = "_".join(partes_nombre[1:-2]) # El campo en el medio
    else:
        nombre_estrella, fibra, campo = "N/A", "N/A", "N/A"

    try:
        with fits.open(archivo) as hdul: # hdul son las páginas del .fits
            cabecera = hdul[0].header    # Cabecera
            datos = hdul[0].data         # Valores de intensidad del telescopio (2048)
            
            ra = cabecera.get('MEANRA', 'N/A')
            dec = cabecera.get('MEANDEC', 'N/A')
            fecha_obs = f"{cabecera.get('UTDATE', 'N/A')} {cabecera.get('UTSTART', '')}".strip()
            tiempo_exp = cabecera.get('EXPOSED', 'N/A')

            snr = 0
            if datos is not None:
                datos_validos = datos[~np.isnan(datos)] # Descarta los valores que sean 'N/A'
                if len(datos_validos) > 0:
                    media = np.mean(datos_validos)
                    desviacion = np.std(datos_validos)
                    if desviacion > 0:
                        snr = round(media / desviacion, 3)

    except Exception as e:
        ra, dec, fecha_obs, tiempo_exp, snr = "Error", "Error", "Error", "Error", "Error"

    datos_estrellas.append({
        "ESTRELLA": nombre_estrella,
        "TIPO": tipo,
        "CAMPO": campo,
        "FIBRA": fibra,
        "RA": ra,
        "DEC": dec,
        "FECHA_OBS": fecha_obs,
        "TIEMPO_EXP": tiempo_exp,
        "SNR": snr,
        "ARCHIVO": archivo.name
    })

columnas = ["ESTRELLA", "TIPO", "CAMPO", "FIBRA", "RA", "DEC", "FECHA_OBS", "TIEMPO_EXP", "SNR", "ARCHIVO"]

with open(archivo_salida, mode='w', newline='', encoding='utf-8') as f:
    writer = csv.DictWriter(f, fieldnames=columnas)
    writer.writeheader()
    writer.writerows(datos_estrellas)

print("Listo!")