# ============================================================
# ESCENARIO 4: Analizador de redes eléctricas Eastron SDM630
# Diccionarios de datos — Tarea 3, Lenguajes Interpretados
# ============================================================

sdm630_map = {
    "0x00": {
        "phase": "L1",
        "data_format": "Float32",
        "alarm_threshold": 250,
    },
    "0x06": {
        "phase": "L1",
        "data_format": "Float32",
        "alarm_threshold": 100,
    },
    "0x46": {
        "phase": "System",
        "data_format": "Float32",
        "alarm_threshold": 52,
    },
}

# Nombres asociados a las direcciones de los registros
register_names = {
    "voltaje l1": "0x00",
    "corriente l1": "0x06",
    "frecuencia de red": "0x46",
}

# Límite numérico de consultas
MAX_QUERIES = 5


def show_header():
    """Muestra el título y los registros disponibles."""
    print("=" * 48)
    print(" CONSULTA DE REGISTROS - EASTRON SDM630")
    print("=" * 48)

    print("\nRegistros disponibles:")
    print("0x00 - Voltaje L1")
    print("0x06 - Corriente L1")
    print("0x46 - Frecuencia de red")


def show_register(address, data):
    """Imprime los datos de un registro encontrado."""
    print("\nConsulta exitosa")
    print(f"Dirección: {address}")
    print(f"Fase o sistema: {data.get('phase', 'No disponible')}")
    print(f"Formato: {data.get('data_format', 'No disponible')}")
    print(f"Umbral de alarma: {data.get('alarm_threshold', 'No disponible')}")


def main():
    """Ejecuta el ciclo de consultas con un límite numérico."""
    show_header()

    for attempt in range(MAX_QUERIES):
        print(f"\nConsulta {attempt + 1} de {MAX_QUERIES}")
        entry = (
            input("Ingrese la dirección o el nombre del registro: ")
            .strip()
            .lower()
        )

        # Permite buscar por dirección o por nombre
        address = register_names.get(entry, entry)

        # Acceso seguro al diccionario principal
        data = sdm630_map.get(address)

        if data is not None:
            show_register(address, data)
        else:
            print("\nConsulta no válida.")
            print("El registro solicitado no existe.")

    print("\nSe alcanzó el límite de consultas.")
    print("Programa finalizado.")


if __name__ == "__main__":
    main()
