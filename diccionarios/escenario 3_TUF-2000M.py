# Medidor de Flujo Ultrasónico TUF-2000M
# LISETH TATIANA SANCHEZ ALVAREZ
# Escenario 3: Consulta segura TUF-2000M

modbus_tuf = {
    "0x01": {
        "unit": "m3/h",
        "multiplier": 0.1,
        "modbus_type": "Holding"
    },
    "0x03": {
        "unit": "m/s",
        "multiplier": 0.01,
        "modbus_type": "Input"
    },
    "0x09": {
        "unit": "m3",
        "multiplier": 1.0,
        "modbus_type": "Holding"
    }
}

nombres = {
    "caudal": "0x01",
    "velocidad": "0x03",
    "totalizador": "0x09"
}

for i in range(5):
    consulta = input("Ingrese registro o nombre (salir para terminar): ").strip().lower()

    if consulta == "salir":
        break

    direccion = nombres.get(consulta, consulta)
    registro = modbus_tuf.get(direccion)

    if registro:
        print("Direccion:", direccion)
        print("Unidad:", registro.get("unit"))
        print("Multiplicador:", registro.get("multiplier"))
        print("Tipo:", registro.get("modbus_type"))
    else:
        print("Error: registro no encontrado.")
