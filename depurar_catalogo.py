import pandas as pd
from tqdm import tqdm
from pathlib import Path

# Localización de las rutas de los archivos
ruta = Path(r"C:\Users\mario\OneDrive\Escritorio\practicas_python")
archivo_entrada = ruta / "catalogo_estrellas_general.csv"
archivo_salida = ruta / "catalogo_estrellas_depurado.csv"

df = pd.read_csv(archivo_entrada)
df['SNR'] = pd.to_numeric(df['SNR'], errors='coerce').fillna(0) # Si el SNR es "Error" entonces ponemos valor 0

estrellas_agrupadas = df.groupby('ESTRELLA') # groupby agrupa las filas en las que "Estrella" sea el mismo
datos_depurados = []

for estrella, datos in tqdm(estrellas_agrupadas, total=len(estrellas_agrupadas), desc="Procesando", unit=" archivos"):
    
    # Separamos las observaciones de esta estrella por color
    observaciones_azules = datos[datos['TIPO'] == 'Azul']
    observaciones_rojas = datos[datos['TIPO'] == 'Rojo']
    
    if not observaciones_azules.empty:
        idx_mejor_azul = observaciones_azules['SNR'].idxmax()
        mejor_azul = observaciones_azules.loc[idx_mejor_azul]
        snr_azul = mejor_azul['SNR']
        archivo_azul = mejor_azul['ARCHIVO']
        ref_datos = mejor_azul
    else:
        snr_azul = 0.0
        archivo_azul = "No observado"
        ref_datos = None

    if not observaciones_rojas.empty:
        idx_mejor_rojo = observaciones_rojas['SNR'].idxmax()
        mejor_rojo = observaciones_rojas.loc[idx_mejor_rojo]
        snr_rojo = mejor_rojo['SNR']
        archivo_rojo = mejor_rojo['ARCHIVO']
        if ref_datos is None:
            ref_datos = mejor_rojo
    else:
        snr_rojo = 0.0
        archivo_rojo = "No observado"
        
    if ref_datos is None:
        continue

    datos_depurados.append({
        "ESTRELLA": estrella,
        "CAMPO": ref_datos['CAMPO'],
        "FIBRA": ref_datos['FIBRA'],
        "RA": ref_datos['RA'],
        "DEC": ref_datos['DEC'],
        "MEJOR_SNR_AZUL": snr_azul,
        "ARCHIVO_MEJOR_AZUL": archivo_azul,
        "MEJOR_SNR_ROJO": snr_rojo,
        "ARCHIVO_MEJOR_ROJO": archivo_rojo,
        "TOTAL_OBS": len(datos)
    })


df_final = pd.DataFrame(datos_depurados)
df_final = df_final.sort_values(by='ESTRELLA') # Ordenamos alfabéticamente el nombre de las estrellas
df_final.to_csv(archivo_salida, index=False)

print("Depurados!")