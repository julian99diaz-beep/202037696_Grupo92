# Liseth Tatiana Sanchez Alvarez
# Escenario 3: Sistema de Bombeo Hidroeléctrico
# Sensor de nivel ultrasónico Microsonic

# Variables iniciales
nivel = 50
monitoreo = True

# Ciclo permanente de monitoreo
while monitoreo:

    # Verificación de falla del sensor
    if nivel == 0 or nivel == 100:
        print("ERROR: Falla de lectura del sensor")
        monitoreo = False

    # Nivel bajo: activar bomba
    elif nivel < 15:
        print("Control: Bomba encendida - Nivel bajo")
        nivel += 5

    # Nivel normal: operación hidráulica
    elif nivel >= 15 and nivel <= 85:
        print("Control: Operación hidráulica normal")
        nivel += 2

    # Nivel alto: apagar bomba
    else:
        print("Control: Bomba apagada - Tanque lleno")
        nivel -= 4

    # Mostrar el nivel actual
    print("Nivel actual del tanque:", nivel, "%")