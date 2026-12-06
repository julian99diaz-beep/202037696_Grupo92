# ============================================================
# ESCENARIO 2: Dosificación de Presión en Red de Gas Natural
# Código auditado y corregido — Tarea 2, Lenguajes Interpretados
# ============================================================


def main():
    """Simula las lecturas de presión de la red de gas natural."""
    pressure = 1.0

    for reading in range(10):
        print(f"\nLectura {reading + 1}: {pressure:.1f} bar")

        if pressure >= 6.0:
            print("CRÍTICO: Ruptura inminente. Abortar.")
            break

        elif pressure < 2.0:
            print("Acción: Inyectando presión a la red")
            pressure += 0.5

        elif pressure >= 2.0 and pressure <= 4.5:
            print("Acción: Flujo nominal estabilizado")
            pressure += 0.1

        else:
            print("Acción: Purga de emergencia abierta")
            pressure -= 0.8


if __name__ == "__main__":
    main()
