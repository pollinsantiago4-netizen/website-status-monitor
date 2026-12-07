import urllib.request
from datetime import datetime

url = "https://unadmexico.mx"
ahora = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

try:
    respuesta = urllib.request.urlopen(url, timeout=10)
    estado = f"[{ahora}] {url} está EN LÍNEA (Código: {respuesta.status})\n"
except Exception as error:
    estado = f"[{ahora}] {url} FALLÓ (Error: {error})\n"

print(estado.strip())

with open("registro.txt", "a", encoding="utf-8") as archivo:
    archivo.write(estado)
