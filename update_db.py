# update_db.py
# ETL de uso habitual: descarga los sorteos del año en curso y del anterior,
# compara con Supabase e inserta solo los que faltan.
#
# Genera un log por ejecución: log_update_YYYY-MM-DD_HH-MM.txt
# Política de retención sugerida: borrar los logs de más de N días/meses.

import os
import time
import urllib.request
import urllib.error
import json
from datetime import datetime
from dotenv import load_dotenv
from supabase import create_client

# --- 1. Cargar credenciales ---
load_dotenv()
SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_SECRET_KEY = os.getenv("SUPABASE_SECRET_KEY")

if not SUPABASE_URL or not SUPABASE_SECRET_KEY:
    raise SystemExit("ERROR: faltan SUPABASE_URL o SUPABASE_SECRET_KEY en el .env")

supabase = create_client(SUPABASE_URL, SUPABASE_SECRET_KEY)

# --- 2. Configuración ---
API_BASE = "https://euromillions.api.pedromealha.dev/v1/draws"
PAUSA = 5.0
MAX_REINTENTOS = 3

# Años a pedir: año en curso y año anterior (calculados automáticamente)
AÑO_ACTUAL = datetime.now().year
AÑOS = [AÑO_ACTUAL, AÑO_ACTUAL - 1]

# Nombre del log con fecha/hora de la ejecución
ahora = datetime.now().strftime("%Y-%m-%d_%H-%M")
LOG_FILE = f"log_update_{ahora}.txt"

# Abrimos el log
with open(LOG_FILE, "w", encoding="utf-8", buffering=1) as log:
    log.write(f"ETL de actualización — {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
    log.write(f"Años a procesar: {AÑOS}\n")
    log.write("=" * 60 + "\n\n")

    total_insertados = 0

    # --- 3. Bucle por año ---
    for año in AÑOS:
        log.write(f"### AÑO {año} ###\n")
        print(f"--- Año {año} ---")

        # 3.1. Llamar a la API con reintentos ante 429
        url = f"{API_BASE}?year={año}"
        sorteos_api = None
        for intento in range(1, MAX_REINTENTOS + 1):
            try:
                with urllib.request.urlopen(url, timeout=15) as respuesta:
                    sorteos_api = json.load(respuesta)
                break
            except urllib.error.HTTPError as e:
                if e.code == 429:
                    espera = 5 * intento
                    msg = f"429 Too Many Requests (intento {intento}/{MAX_REINTENTOS}), esperando {espera}s..."
                    print(msg)
                    log.write(msg + "\n")
                    time.sleep(espera)
                else:
                    msg = f"ERROR HTTP: {e}"
                    print(msg)
                    log.write(msg + "\n")
                    break
            except Exception as e:
                msg = f"ERROR al llamar a la API: {e}"
                print(msg)
                log.write(msg + "\n")
                break

        if sorteos_api is None:
            log.write("No se pudo obtener este año. Se salta.\n\n")
            time.sleep(PAUSA)
            continue

        # 3.2. Ordenar por fecha
        sorteos_api.sort(key=lambda s: s["date"])

        # 3.3. Leer fechas existentes en Supabase para este año
        inicio = f"{año}-01-01"
        fin = f"{año}-12-31"
        respuesta_db = (
            supabase.table("sorteos")
            .select("fecha")
            .gte("fecha", inicio)
            .lte("fecha", fin)
            .execute()
        )
        fechas_existentes = {fila["fecha"] for fila in respuesta_db.data}

        # 3.4. Filtrar sorteos nuevos
        sorteos_nuevos = [s for s in sorteos_api if s["date"] not in fechas_existentes]

        # 3.5. Insertar si hay nuevos
        if sorteos_nuevos:
            filas = []
            for s in sorteos_nuevos:
                filas.append({
                    "fecha": s["date"],
                    "combinacion": [int(n) for n in s["numbers"]],
                    "estrellas": [int(e) for e in s["stars"]],
                })
            try:
                supabase.table("sorteos").insert(filas).execute()
                msg = f"Insertados {len(filas)} sorteos nuevos (de {len(sorteos_api)} recibidos)"
                print(msg)
                log.write(msg + "\n")
                total_insertados += len(filas)
            except Exception as e:
                msg = f"ERROR al insertar: {e}"
                print(msg)
                log.write(msg + "\n")
        else:
            msg = f"Sin sorteos nuevos (los {len(sorteos_api)} ya existían)"
            print(msg)
            log.write(msg + "\n")

        log.write("\n" + "-" * 60 + "\n\n")
        time.sleep(PAUSA)

    # Pie del log
    log.write("=" * 60 + "\n")
    log.write(f"Total insertados en esta ejecución: {total_insertados}\n")
    log.write("ETL completado.\n")

print()
print(f"Total insertados: {total_insertados}")
print(f"Log: {LOG_FILE}")