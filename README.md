jhojan_oyuela
# 202037696_Grupo92
Proyecto colaborativo de la Tarea 5 del curso Lenguajes Interpretados de la UNAD. Integración, optimización, estandarización y documentación de módulos de software desarrollados durante el curso.

## Contenido

| Archivo | Descripción |
|---|---|
| `tarea_2_control_temperatura_autoclave_alimentos.py` | Control de temperatura de una autoclave (sensor MAX31855) |
| `tarea_3_diccionario.py` | Consulta de registros del sensor BME680 mediante diccionarios |
| `pyproject.toml` | Reglas de estilo PEP 8 para la revisión con Ruff |
| `requirements-dev.txt` | Herramientas de desarrollo (Ruff) |

## Requisitos

- Python 3.10 o superior
- Git

Los scripts no necesitan librerías externas.

## Ejecución

```bash
python tarea_2_control_temperatura_autoclave_alimentos.py
python tarea_3_diccionario.py
```

## Revisión de estilo PEP 8

Reglas del proyecto: 4 espacios de indentación, nombres en `snake_case`
y líneas de máximo 79 caracteres.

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
4. Subir la rama: `git push -u origin

# 202037696_Grupo92 - Tarea 5 Lenguajes Interpretados

Proyecto colaborativo de la Tarea 5 del curso Lenguajes
Interpretados de la UNAD. Integración, optimización,
estandarización y documentación de módulos de software
desarrollados durante el curso.

## Integrantes y roles
| Integrante | Usuario GitHub | Rol |
|---|---|---|
| Julian Diaz | julian99diaz-beep | Líder de Integración |
| Jhojan Fernando Oyuela Rincón | JhojanOyuela | Auditor PEP 8 |
| Luis Daniel Alarcón Cañizalez | luisdanielalarconcanizales7-prog | Redactor Técnico |
| Liseth Tatiana Sánchez Álvarez | liseth-sanchez | Revisor de Calidad |

## Estructura
- `scripts_control/`: scripts de control (Tarea 2)
- `diccionarios/`: diccionarios de datos (Tarea 3)

## Estándar de código
PEP 8: 4 espacios de indentación, snake_case y líneas de
máximo 79 caracteres.
main
