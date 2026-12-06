import time

# ESCENARIO 5: Gestión de Voltaje en Banco de Baterías de Nodo UNAD
# Sensor: INA219 (banco de baterías de 24 V)

# 1. Inicialización segura de variables de estado
chequeo_baterias = True
corte_baja = False
banco_saturado = False
voltios = 19.0  # Valor inicial de prueba (en V)
ciclos = 0
max_ciclos = 15  # Límite de seguridad para que la simulación en VS Code se detenga sola

# 2. Lazo continuo de supervisión y protección
while chequeo_baterias and ciclos < max_ciclos:
    ciclos += 1

    # Prioridad máxima: Sobretensión extrema (> 30 V)
    if voltios > 30:
        corte_baja = False
        banco_saturado = False
        print(f"[Ciclo {ciclos:02d}] PELIGRO ({voltios} V): Sobretensión extrema. Fusible abierto.")
        chequeo_baterias = False

    # Umbral inferior: Corte de carga no prioritaria (< 21 V)
    elif voltios < 21:
        corte_baja = True
        banco_saturado = False
        print(f"[Ciclo {ciclos:02d}] Protección ({voltios} V): corte_baja -> Desconexión de carga por descarga.")
        voltios += 1.0

    # Rango nominal: Flotación segura (21 V - 27.5 V)
    elif voltios <= 27.5:
        corte_baja = False
        banco_saturado = False
        print(f"[Ciclo {ciclos:02d}] Protección ({voltios} V): Sistema operativo en flotación segura.")
        voltios += 0.2

    # Umbral superior: Banco saturado (> 27.5 V y <= 30 V)
    else:
        corte_baja = False
        banco_saturado = True
        print(f"[Ciclo {ciclos:02d}] Protección ({voltios} V): banco_saturado -> Disipador térmico activado.")
        voltios -= 1.5

    voltios = round(voltios, 1)  # Evita errores de acumulación en coma flotante
    time.sleep(0.5)  # Pausa de 0.5 s para visualizar cada lectura en consola

print("--- Fin del monitoreo ---")
