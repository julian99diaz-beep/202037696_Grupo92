
mapa_bme680 = {
    "0x60": {
        "status": True,
        "calib_val": 12,
        "limit": 100
    },
    "0x61": {
        "status": True,
        "calib_val": 55,
        "limit": 200
    },
    "0x62": {
        "status": False,
        "calib_val": 88,
        "limit": 90
    }
}

# Nombres asociados a las direcciones del escenario didáctico
nombres_registros = {
    "filtro": "0x60",
    "control_gas": "0x61",
    "humedad": "0x62"
}

MAX_CONSULTAS = 5

print("=== CONSULTA DE REGISTROS BME680 ===")
print("Direcciones: 0x60, 0x61, 0x62")
print("Nombres: filtro, control_gas, humedad")
print("Escriba 'salir' para terminar.\n")

for intento in range(1, MAX_CONSULTAS + 1):
    consulta = input(
        f"Consulta {intento}/{MAX_CONSULTAS} - "
        "Ingrese dirección o nombre: "
    ).strip().lower()

    if consulta == "salir":
        print("Programa finalizado.")
        break

    # Resolver el nombre o utilizar la dirección ingresada
    direccion = nombres_registros.get(consulta, consulta)

    # Acceso seguro al diccionario principal
    registro = mapa_bme680.get(direccion)

    if registro is not None:
        print(f"\nRegistro encontrado: {direccion}")
        print("-" * 32)

        for parametro, valor in registro.items():
            print(f"{parametro:<12}: {valor}")

        print("-" * 32)

    else:
        print(f"Error controlado: '{consulta}' no existe.")
        print("Ingrese una dirección o nombre válido.\n")

else:
    print("\nLímite de consultas alcanzado.")
    print("Programa finalizado.")
