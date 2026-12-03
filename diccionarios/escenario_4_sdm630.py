# TAREA 3 - LENGUAJES INTERPRETADOS
# Escenario 4: Analizador de redes eléctricas Eastron SDM630

power_sdm = {
    "0x00": {
        "phase": "L1",
        "data_format": "Float32",
        "alarm_threshold": 250
    },
    "0x06": {
        "phase": "L1",
        "data_format": "Float32",
        "alarm_threshold": 100
    },
    "0x46": {
        "phase": "System",
        "data_format": "Float32",
        "alarm_threshold": 52
    }
}

# Nombres asociados a las direcciones de los registros
nombres_registros = {
    "voltaje l1": "0x00",
    "corriente l1": "0x06",
    "frecuencia de red": "0x46"
}

# Limite numerico de consultas
MAX_CONSULTAS = 5

print("=" * 48)
print(" CONSULTA DE REGISTROS - EASTRON SDM630")
print("=" * 48)

print("\nRegistros disponibles:")
print("0x00 - Voltaje L1")
print("0x06 - Corriente L1")
print("0x46 - Frecuencia de red")

for intento in range(MAX_CONSULTAS):
    print(f"\nConsulta {intento + 1} de {MAX_CONSULTAS}")
    entrada = input(
        "Ingrese la direccion o el nombre del registro: "
    ).strip().lower()

    # Permite buscar por direccion o por nombre
    direccion = nombres_registros.get(entrada, entrada)

    # Acceso seguro al diccionario principal
    datos = power_sdm.get(direccion)

    if datos is not None:
        print("\nConsulta exitosa")
        print(f"Direccion: {direccion}")
        print(f"Fase o sistema: {datos.get('phase', 'No disponible')}")
        print(f"Formato: {datos.get('data_format', 'No disponible')}")
        print(
            "Umbral de alarma: "
            f"{datos.get('alarm_threshold', 'No disponible')}"
        )
    else:
        print("\nConsulta no valida.")
        print("El registro solicitado no existe.")

print("\nSe alcanzo el limite de consultas.")
print("Programa finalizado.")
