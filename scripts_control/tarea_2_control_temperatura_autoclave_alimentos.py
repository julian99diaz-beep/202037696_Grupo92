# ============================================================
# ESCENARIO 3: Sistema de Bombeo Hidroeléctrico
# Sensor: Ultrasónico Microsonic (Rango 0% - 100%)
# ============================================================

import time

# Límite de seguridad para que la simulación se detenga sola
MAX_CYCLES = 15


def main():
    """Simula la supervisión y el control del nivel del tanque."""
    # 1. Inicialización segura de variables de estado
    monitoring = True
    pump_on = False
    level = 10  # Valor inicial de prueba (en %)
    cycles = 0

    # 2. Lazo continuo de supervisión y control
    while monitoring and cycles < MAX_CYCLES:
        cycles += 1

        # Restricción crítica: zona ciega o saturación del sensor (0% o 100%)
        if level <= 0 or level >= 100:
            pump_on = False
            print(
                f"[Ciclo {cycles}] ERROR ({level}%): "
                "Falla de lectura del sensor. Parada crítica."
            )
            monitoring = False

        # Umbral inferior: activación de llenado (< 15%)
        elif level < 15:
            pump_on = True
            print(
                f"[Ciclo {cycles}] Control ({level}%): "
                "Bomba ENCENDIDA (bomba_on) - Nivel bajo."
            )
            level += 5

        # Rango nominal: operación hidráulica estable (15% - 85%)
        elif 15 <= level <= 85:
            status = "ENCENDIDA" if pump_on else "APAGADA"
            print(
                f"[Ciclo {cycles}] Control ({level}%): "
                f"Operación normal - Bomba {status}."
            )
            level += 2 if pump_on else -2

        # Umbral superior: protección contra rebose (> 85%)
        else:
            pump_on = False
            print(
                f"[Ciclo {cycles}] Control ({level}%): "
                "Bomba APAGADA (bomba_off) - Tanque lleno."
            )
            level -= 4

        # Pausa de 0.5 s para visualizar cada lectura en consola
        time.sleep(0.5)

    print("--- Fin del monitoreo ---")


if __name__ == "__main__":
    main()
