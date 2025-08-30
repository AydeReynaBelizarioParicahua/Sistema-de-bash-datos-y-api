# test_upload.py
import requests
import json
from faker import Faker
import random

# ======================================
# CONFIGURACIÓN
URL = "http://127.0.0.1:8000/upload_json"  # tu endpoint
NUM_REGISTROS = 1000  # cantidad de registros a generar
fake = Faker("es_ES")  # español genérico, estable en todas las versiones

# ======================================
# GENERAR DATOS DE PRUEBA
data = []
for _ in range(NUM_REGISTROS):
    data.append({
        "id_cliente": random.randint(1, 50),
        "id_producto": random.randint(1, 20),
        "id_fecha": int(fake.date(pattern="%Y%m%d")),  # fecha como entero YYYYMMDD
        "cantidad": random.randint(1, 10),
        "total": round(random.uniform(10, 500), 2)
    })

print(f"Enviando {NUM_REGISTROS} registros a {URL} ...")

try:
    response = requests.post(
        URL,
        data=json.dumps(data),
        headers={"Content-Type": "application/json"}
    )

    print("Status Code:", response.status_code)

    # Intentar parsear como JSON, si falla mostrar texto crudo
    try:
        print("Respuesta:", response.json())
    except requests.exceptions.JSONDecodeError:
        print("⚠️ La respuesta no es JSON, mostrando contenido crudo:")
        print(response.text)

except Exception as e:
    print("❌ Error al hacer la petición:", str(e))