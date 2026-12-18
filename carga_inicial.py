# carga_inicial.py
# Carga inicial del histórico de Euromillones (2004 → año actual).
# Itera año a año, llama a la API con ?year=AAAA, compara con Supabase
# e inserta solo los sorteos que faltan. Es idempotente: se puede
# re-ejecutar sin duplicar nada.
#
# Genera un único log: log_carga_inicial.txt

import os
import time
import urllib.request
import json
import urllib.request
import urllib.error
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
AÑO_INICIO = 2004
AÑO_FIN = datetime.now().year
PAUSA = 3.0          
MAX_REINTENTOS = 3   
AÑOS_EXCEPCION = {2004, 2011}
LOG_FILE = "log_carga_inicial.txt"

# Abrimos el log una sola vez en modo "w" (sobrescribe si existía).
# El bloque "with" cierra el archivo automáticamente al salir.
with open(LOG_FILE, "w", encoding="utf-8", buffering = 1) as log:
    log.write(f"Carga inicial: años {AÑO_INICIO} → {AÑO_FIN}\n")
    log.write(f"Total de años a procesar: {AÑO_FIN - AÑO_INICIO + 1}\n")
    log.write("=" * 60 + "\n\n")

    # --- 3. Bucle por año ---
    for año in range(AÑO_INICIO, AÑO_FIN + 1):
        # Separador visible entre años
        log.write(f"### AÑO {año} ###\n")
        print(f"--- Año {año} ---")

        # 3.1. Llamar a la API (con reintentos si hay error 429)
        url = f"{API_BASE}?year={año}"
        sorteos_api = None
        for intento in range(1, MAX_REINTENTOS + 1):
            try:
                with urllib.request.urlopen(url, timeout = 15) as respuesta:
                    sorteos_api = json.load(respuesta)
                break  # éxito, salimos del bucle de reintentos
            except urllib.error.HTTPError as e:
                if e.code == 429:
                    espera = 5 * intento  # 5s, 10s, 15s
                    msg = f"429 Too Many Requests (intento {intento}/{MAX_REINTENTOS}), esperando {espera}s..."
                    print(msg)
                    log.write(msg + "\n")
                    time.sleep(espera)
                else:
                    msg = f"ERROR HTTP al llamar a la API: {e}"
                    print(msg)
                    log.write(msg + "\n")
                    break
            except Exception as e:
                msg = f"ERROR al llamar a la API: {e}"
                print(msg)
                log.write(msg + "\n")
                break

        if sorteos_api is None:
            # no se pudo obtener este año tras los reintentos
            log.write("\n" + "-" * 60 + "\n\n")
            time.sleep(PAUSA)
            continue

        # 3.2. Validar el número de sorteos (excepto años con excepción histórica)
        n = len(sorteos_api)
        if año not in AÑOS_EXCEPCION:
            if n < 104 or n > 106:
                msg = f"AVISO: {año} devolvió {n} sorteos (esperado 104-106)"
                print(msg)
                log.write(msg + "\n")
        else:
            log.write(f"(Año con excepción histórica: se esperan menos de 104 sorteos)\n")

        # 3.3. Ordenar por fecha
        sorteos_api.sort(key=lambda s: s["date"])

        # 3.4. Leer fechas existentes en Supabase para este año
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

        # 3.5. Filtrar sorteos nuevos
        sorteos_nuevos = [s for s in sorteos_api if s["date"] not in fechas_existentes]

        # 3.6. Transformar e insertar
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
                msg = f"Insertados {len(filas)} sorteos nuevos (de {n} recibidos)"
                print(msg)
                log.write(msg + "\n")
            except Exception as e:
                msg = f"ERROR al insertar: {e}"
                print(msg)
                log.write(msg + "\n")
        else:
            msg = f"Sin sorteos nuevos (los {n} ya existían)"
            print(msg)
            log.write(msg + "\n")

        # Separador de fin de año
        log.write("\n" + "-" * 60 + "\n\n")
        time.sleep(PAUSA)

    # Pie del log
    log.write("=" * 60 + "\n")
    log.write("Carga inicial completada.\n")

print()
print(f"Carga inicial completada. Revisa {LOG_FILE}.")