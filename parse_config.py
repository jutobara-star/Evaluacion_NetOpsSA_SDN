import json
import time

# abrir archivo
config_file = open("myfile.json")

# cargar JSON
parsed_config = json.load(config_file)

# mostrar tipo
print(type(parsed_config))

# obtener token
token = parsed_config["token"]
expira = parsed_config["expires"]

# tiempo actual
tiempo_actual = int(time.time())

# cálculo
segundos_restantes = expira - tiempo_actual

print("Token:", token)
print("Tiempo restante:", segundos_restantes, "segundos")
