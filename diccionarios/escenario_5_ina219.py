# ============================================================
# ESCENARIO 5: Consulta segura INA219
# LUIS DANIEL ALARCÓN CAÑIZALEZ
# ============================================================

ina219_map = {
    "0x00": {
        "name": "configuracion",
        "unit": None,
        "lsb": None,
        "access": "R/W",
        "range": "16 bits (reset 0x399F)",
    },
    "0x01": {
        "name": "voltaje_shunt",
        "unit": "mV",
        "lsb": 0.01,
        "access": "R",
        "range": "+-40 mV (PGA /1)",
    },
    "0x02": {
        "name": "voltaje_bus",
        "unit": "V",
        "lsb": 0.004,
        "access": "R",
        "range": "0 a 26 V",
        # Las claves de los umbrales se muestran al usuario
        "thresholds": {
            "corte_baja": 21.0,
            "flotacion_max": 27.5,
            "apertura_fisica": 30.0,
        },
    },
    "0x03": {
        "name": "potencia",
        "unit": "W",
        "lsb": None,
        "access": "R",
        "range": "Según calibración",
    },
    "0x04": {
        "name": "corriente",
        "unit": "A",
        "lsb": None,
        "access": "R",
        "range": "Según calibración",
    },
    "0x05": {
        "name": "calibracion",
        "unit": None,
        "lsb": None,
        "access": "R/W",
        "range": "16 bits",
    },
}

MAX_QUERIES = 5


def build_name_table():
    """Crea la tabla inversa: nombre de registro -> dirección."""
    register_names = {}
    for address, data in ina219_map.items():
        register_names[data["name"]] = address
    return register_names


def show_register(address, register):
    """Imprime los datos de un registro encontrado."""
    print("Dirección:", address)
    print("Nombre:", register.get("name"))
    print("Unidad:", register.get("unit"))
    print("LSB:", register.get("lsb"))
    print("Acceso:", register.get("access"))
    print("Rango:", register.get("range"))
    thresholds = register.get("thresholds")
    if thresholds:
        for key, value in thresholds.items():
            print("Umbral", key + ":", value, "V")


def main():
    """Ejecuta el ciclo de consultas con un límite numérico."""
    register_names = build_name_table()

    for attempt in range(MAX_QUERIES):
        query = input("Ingrese dirección o nombre (salir para terminar): ")
        query = query.strip().lower().replace(" ", "_")

        if query == "salir":
            break

        address = register_names.get(query, query)
        register = ina219_map.get(address)

        if register:
            show_register(address, register)
        else:
            print("Error: registro no encontrado.")


if __name__ == "__main__":
    main()
