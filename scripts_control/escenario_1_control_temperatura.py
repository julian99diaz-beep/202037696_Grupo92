# ============================================================
# ESCENARIO 1: Control de Temperatura en Autoclave de Alimentos
# Sensor: MAX31855 (termopar tipo K) — Analog Devices
# Código auditado y corregido — Tarea 2, Lenguajes Interpretados
# ============================================================

# --- Inicialización de variables ---
sistema_activo = (
    True  # Bandera que controla el ciclo mientras el sistema opera
)
temperatura = (
    100.0  # Temperatura inicial (°C), simula la primera lectura del sensor
)

# --- Límite de seguridad para evitar bucle infinito durante la simulación ---
MAX_ITERACIONES = 50
iteracion = 0

# --- Ciclo principal de monitoreo (muestreo continuo del datasheet) ---
while sistema_activo and iteracion < MAX_ITERACIONES:
    # Prioridad 1: condición crítica de seguridad física (umbral > 130°C)
    if temperatura > 130:
        print(
            f"[{iteracion}] ALERTA CRÍTICA: Parada de emergencia "
            f"(temperatura = {temperatura:.1f}°C)"
        )
        sistema_activo = False

    # Prioridad 2: temperatura por debajo del rango operativo (< 115°C)
    elif temperatura < 115:
        print(
            f"[{iteracion}] Estado: Calentando autoclave "
            f"(temperatura = {temperatura:.1f}°C)"
        )
        temperatura += 2

    # Prioridad 3: rango estable de esterilización (115°C a 121°C)
    elif temperatura >= 115 and temperatura <= 121:
        print(
            f"[{iteracion}] Estado: Fase estable de esterilización "
            f"(temperatura = {temperatura:.1f}°C)"
        )
        temperatura += 1

    # Prioridad 4: por descarte, temperatura entre 121°C y 130°C → enfriamiento
    else:
        print(
            f"[{iteracion}] Estado: Enfriamiento activo "
            f"(temperatura = {temperatura:.1f}°C)"
        )
        temperatura -= 3

    iteracion += 1

# --- Mensaje final de cierre del ciclo ---
if iteracion >= MAX_ITERACIONES:
    print(
        "Simulación finalizada: se alcanzó el número máximo "
        "de iteraciones de prueba."
    )
else:
    print(
        "Simulación finalizada: el sistema se detuvo por "
        "la condición de seguridad física."
    )
