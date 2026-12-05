# 202037696_Grupo92 - Tarea 5 Lenguajes Interpretados

Proyecto colaborativo de la Tarea 5 del curso Lenguajes Interpretados
de la UNAD. Integración, optimización, estandarización y documentación
de módulos de software desarrollados durante el curso.

## Integrantes y roles

| Integrante | Usuario GitHub | Rol |
|---|---|---|
| Julian Diaz | julian99diaz-beep | Líder de Integración |
| Jhojan Fernando Oyuela Rincón | JhojanOyuela | Auditor PEP 8 |
| Luis Daniel Alarcón Cañizalez | luisdanielalarconcanizales7-prog | Redactor Técnico |
| Liseth Tatiana Sánchez Álvarez | liseth-sanchez | Revisor de Calidad |

## Estructura

| Archivo | Descripción |
|---|---|
| `scripts_control/escenario_1_control_temperatura.py` | Control de temperatura de una autoclave (sensor MAX31855) |
| `scripts_control/escenario_2_presion_gas.py` | Dosificación de presión en una red de gas natural |
| `diccionarios/escenario_1_bme680.py` | Consulta de registros del sensor BME680 mediante diccionarios |
| `diccionarios/escenario_4_sdm630.py` | Consulta de registros del analizador Eastron SDM630 |
| `pyproject.toml` | Reglas de estilo PEP 8 para la revisión con Ruff |
| `requirements-dev.txt` | Herramientas de desarrollo (Ruff) |

- `scripts_control/`: scripts de control (Tarea 2)
- `diccionarios/`: diccionarios de datos (Tarea 3)

## Requisitos

- Python 3.10 o superior
- Git

Los scripts no necesitan librerías externas.

## Ejecución

```bash
python scripts_control/escenario_1_control_temperatura.py
python scripts_control/escenario_2_presion_gas.py
python diccionarios/escenario_1_bme680.py
python diccionarios/escenario_4_sdm630.py
```

## Estándar de código

PEP 8: 4 espacios de indentación, `snake_case` y líneas de máximo
79 caracteres.

Convenciones del proyecto:

- Identificadores (variables, funciones, constantes y claves de
  diccionarios) en inglés.
- Comentarios, docstrings y mensajes al usuario en español, con tildes.
- Sin código suelto: cada script define sus funciones y las ejecuta
  desde `main()`, protegido con `if __name__ == "__main__":`.

## Revisión de estilo PEP 8

Instalar la herramienta de revisión:

```bash
python -m pip install -r requirements-dev.txt
```

Revisar todos los archivos (solo detecta, no modifica nada):

```bash
python -m ruff check .
```

Revisar únicamente los nombres que no cumplen `snake_case`:

```bash
python -m ruff check --select N .
```

Corregir automáticamente lo que se pueda (modifica los archivos):

```bash
python -m ruff check --fix .
python -m ruff format .
```

Los nombres que no cumplan `snake_case` y las líneas largas en
comentarios o textos deben corregirse manualmente.

## Flujo de trabajo en Git

1. Clonar el repositorio.
2. Crear una rama propia: `git checkout -b nombre_apellido`.
3. Hacer commits con mensajes claros: `git add .` y `git commit -m "..."`.
4. Subir la rama: `git push -u origin nombre_apellido`.
5. Abrir un Pull Request hacia `main`.
