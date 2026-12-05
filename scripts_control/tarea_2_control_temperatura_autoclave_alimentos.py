import time

# ESCENARIO 3: Sistema de Bombeo Hidroeléctrico
# Sensor: Ultrasónico Microsonic (Rango 0% - 100%)

# 1. Inicialización segura de variables de estado
monitoreo = True
bomba_on = False
nivel = 10  # Valor inicial de prueba (en %)
ciclos = 0
max_ciclos = 15  # Límite de seguridad para que la simulación se detenga sola

# 2. Lazo continuo de supervisión y control
while monitoreo and ciclos < max_ciclos:
    ciclos += 1

    # Restricción crítica: Zona ciega o saturación del sensor (0% o 100%)
    if nivel <= 0 or nivel >= 100:
        bomba_on = False
        print(f"[Ciclo {ciclos}] ERROR ({nivel}%): Falla de lectura del sensor. Parada crítica.")
        monitoreo = False

    # Umbral inferior: Activación de llenado (< 15%)
    elif nivel < 15:
        bomba_on = True
        print(f"[Ciclo {ciclos}] Control ({nivel}%): Bomba ENCENDIDA (bomba_on) - Nivel bajo.")
        nivel += 5

    # Rango nominal: Operación hidráulica estable (15% - 85%)
    elif 15 <= nivel <= 85:
        estado = "ENCENDIDA" if bomba_on else "APAGADA"
        print(f"[Ciclo {ciclos}] Control ({nivel}%): Operación normal - Bomba {estado}.")
        nivel += 2 if bomba_on else -2

    # Umbral superior: Protección contra rebose (> 85%)
    else:
        bomba_on = False
        print(f"[Ciclo {ciclos}] Control ({nivel}%): Bomba APAGADA (bomba_off) - Tanque lleno.")
        nivel -= 4

    time.sleep(0.5)  # Pausa de 0.5 s para visualizar cada lectura en consola

print("--- Fin del monitoreo ---")
