# ============================================================
# ESCENARIO 1: Control de Temperatura en Autoclave de Alimentos
# Sensor: MAX31855 (termopar tipo K) — Analog Devices
# Código auditado y corregido — Tarea 2, Lenguajes Interpretados
# ============================================================

# --- Límite de seguridad para evitar bucle infinito durante la simulación ---
MAX_ITERATIONS = 50


def main():
    """Simula el monitoreo continuo de la temperatura del autoclave."""
    # --- Inicialización de variables ---
    system_active = (
        True  # Bandera que controla el ciclo mientras el sistema opera
    )
    temperature = (
        100.0  # Temperatura inicial (°C), simula la primera lectura del sensor
    )
    iteration = 0

    # --- Ciclo principal de monitoreo (muestreo continuo del datasheet) ---
    while system_active and iteration < MAX_ITERATIONS:
        # Prioridad 1: condición crítica de seguridad física (umbral > 130°C)
        if temperature > 130:
            print(
                f"[{iteration}] ALERTA CRÍTICA: Parada de emergencia "
                f"(temperatura = {temperature:.1f}°C)"
            )
            system_active = False

        # Prioridad 2: temperatura por debajo del rango operativo (< 115°C)
        elif temperature < 115:
            print(
                f"[{iteration}] Estado: Calentando autoclave "
                f"(temperatura = {temperature:.1f}°C)"
            )
            temperature += 2

        # Prioridad 3: rango estable de esterilización (115°C a 121°C)
        elif temperature >= 115 and temperature <= 121:
            print(
                f"[{iteration}] Estado: Fase estable de esterilización "
                f"(temperatura = {temperature:.1f}°C)"
            )
            temperature += 1

        # Prioridad 4: por descarte, temperatura entre 121°C y 130°C
        # → enfriamiento
        else:
            print(
                f"[{iteration}] Estado: Enfriamiento activo "
                f"(temperatura = {temperature:.1f}°C)"
            )
            temperature -= 3

        iteration += 1

    # --- Mensaje final de cierre del ciclo ---
    if iteration >= MAX_ITERATIONS:
        print(
            "Simulación finalizada: se alcanzó el número máximo "
            "de iteraciones de prueba."
        )
    else:
        print(
            "Simulación finalizada: el sistema se detuvo por "
            "la condición de seguridad física."
        )


if __name__ == "__main__":
    main()
