# Escenario 5: Consulta segura INA219
# LUIS DANIEL ALARCON CAÑIZALEZ

ina219 = {
    "0x00": {
        "nombre": "configuracion",
        "unidad": None,
        "lsb": None,
        "acceso": "R/W",
        "rango": "16 bits (reset 0x399F)"
    },
    "0x01": {
        "nombre": "voltaje_shunt",
        "unidad": "mV",
        "lsb": 0.01,
        "acceso": "R",
        "rango": "+-40 mV (PGA /1)"
    },
    "0x02": {
        "nombre": "voltaje_bus",
        "unidad": "V",
        "lsb": 0.004,
        "acceso": "R",
        "rango": "0 a 26 V",
        "umbrales": {
            "corte_baja": 21.0,
            "flotacion_max": 27.5,
            "apertura_fisica": 30.0
        }
    },
    "0x03": {
        "nombre": "potencia",
        "unidad": "W",
        "lsb": None,
        "acceso": "R",
        "rango": "Segun calibracion"
    },
    "0x04": {
        "nombre": "corriente",
        "unidad": "A",
        "lsb": None,
        "acceso": "R",
        "rango": "Segun calibracion"
    },
    "0x05": {
        "nombre": "calibracion",
        "unidad": None,
        "lsb": None,
        "acceso": "R/W",
        "rango": "16 bits"
    }
}

# Tabla inversa: nombre de registro -> direccion
nombres = {}
for direccion, datos in ina219.items():
    nombres[datos["nombre"]] = direccion
MAX_CONSULTAS = 5

for intento in range(MAX_CONSULTAS):
    consulta = input("Ingrese direccion o nombre (salir para terminar): ")
    consulta = consulta.strip().lower().replace(" ", "_")

    if consulta == "salir":
        break

    direccion = nombres.get(consulta, consulta)
    registro = ina219.get(direccion)

    if registro:
        print("Direccion:", direccion)
        print("Nombre:", registro.get("nombre"))
        print("Unidad:", registro.get("unidad"))
        print("LSB:", registro.get("lsb"))
        print("Acceso:", registro.get("acceso"))
        print("Rango:", registro.get("rango"))
        umbrales = registro.get("umbrales")
        if umbrales:
            for clave, valor in umbrales.items():
                print("Umbral", clave + ":", valor, "V")
    else:
        print("Error: registro no encontrado.")
