# ============================================================
# ESCENARIO 1: Consulta de registros del sensor BME680
# Diccionarios de datos — Tarea 3, Lenguajes Interpretados
# ============================================================

bme680_map = {
    "0x60": {"status": True, "calib_val": 12, "limit": 100},
    "0x61": {"status": True, "calib_val": 55, "limit": 200},
    "0x62": {"status": False, "calib_val": 88, "limit": 90},
}

# Nombres asociados a las direcciones del escenario didáctico
register_names = {
    "filtro": "0x60",
    "control_gas": "0x61",
    "humedad": "0x62",
}

MAX_QUERIES = 5


def show_header():
    """Muestra el título y las opciones de consulta disponibles."""
    print("=== CONSULTA DE REGISTROS BME680 ===")
    print("Direcciones: 0x60, 0x61, 0x62")
    print("Nombres: filtro, control_gas, humedad")
    print("Escriba 'salir' para terminar.\n")


def show_register(address, register):
    """Imprime los parámetros de un registro encontrado."""
    print(f"\nRegistro encontrado: {address}")
    print("-" * 32)

    for parameter, value in register.items():
        print(f"{parameter:<12}: {value}")

    print("-" * 32)


def main():
    """Ejecuta el ciclo de consultas con un límite numérico."""
    show_header()

    for attempt in range(1, MAX_QUERIES + 1):
        query = (
            input(
                f"Consulta {attempt}/{MAX_QUERIES} - "
                "Ingrese dirección o nombre: "
            )
            .strip()
            .lower()
        )

        if query == "salir":
            print("Programa finalizado.")
            break

        # Resolver el nombre o utilizar la dirección ingresada
        address = register_names.get(query, query)

        # Acceso seguro al diccionario principal
        register = bme680_map.get(address)

        if register is not None:
            show_register(address, register)

        else:
            print(f"Error controlado: '{query}' no existe.")
            print("Ingrese una dirección o nombre válido.\n")

    else:
        print("\nLímite de consultas alcanzado.")
        print("Programa finalizado.")


if __name__ == "__main__":
    main()
