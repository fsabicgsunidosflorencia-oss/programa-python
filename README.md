# Evaluación Final POA – Problema 5: Control y Clasificación de Horas Semanales

Solución interactiva desarrollada en **Python** para registrar, editar y calcular el total de horas trabajadas durante la semana laboral por cada integrante de un equipo, clasificando automáticamente su jornada laboral.

## 📋 Descripción del Problema

Una matriz bidimensional registra las horas trabajadas por un equipo de **4 recursos** durante la semana laboral con la siguiente estructura:

```text
[Nombre del recurso, Lunes, Martes, Miércoles, Jueves, Viernes]
```

### Reglas de Negocio

* **Cálculo semanal:** Sumar las horas registradas de lunes a viernes para cada recurso.
* **Clasificación de jornada:**
  * Si el total de horas semanales es **mayor a 40** (`> 40`), se clasifica como **`Sobretiempo`**.
  * Si el total de horas semanales **no excede las 40 horas** (`<= 40`), se clasifica como **`Horario estándar`**.
* **Salida:** Mostrar en consola el detalle diario, el nombre del recurso, el total de horas semanales trabajadas y la clasificación de su jornada.

## ✨ Funcionalidades del Programa

* **Matriz precargada de demostración:** Inicia con 4 recursos de ejemplo listos para consultar.
* **Ingreso interactivo completo:** Permite registrar desde consola los 4 recursos junto con sus horas diarias de lunes a viernes.
* **Edición dinámica en tiempo real:** Permite modificar el nombre o las horas de cualquier recurso (ya sea la semana completa o un día específico) y recalcular al instante su clasificación laboral.
* **Validación de entradas:** Controla nombres vacíos, valores no numéricos, números negativos y acepta decimales con punto (`.`) o coma (`,`).

## 📂 Estructura del Repositorio

```text
├── control_horas_semanales.py   # Código fuente principal interactivo y modular
└── README.md                    # Documentación del proyecto
```

## ⚙️ Requisitos y Ejecución

### Requisitos previos

* **Python 3.10** o superior instalado en el sistema (no requiere librerías externas).

### Pasos para ejecutar el programa

1. Clona este repositorio o descarga el archivo `control_horas_semanales.py`:

   ```bash
   git clone https://github.com/fsabicgsunidosflorencia-oss/programa-python/edit/main/README.md

2. Ejecuta el script desde la terminal:

   ```bash
   python control_horas_semanales.py
   ```

   *(En algunos sistemas puede ser `python3 control_horas_semanales.py`)*

## 🖥️ Ejemplo de Menú y Salida

```text
=== CONTROL DE HORAS SEMANALES (PROBLEMA 5) ===
1. Ver reporte y clasificación de jornada
2. Ingresar nuevamente los 4 recursos y sus horas
3. Modificar un usuario o sus horas trabajadas
4. Salir

================================================================================================
#   RECURSO              LUN   MAR   MIÉ   JUE   VIE |   TOTAL | CLASIFICACIÓN
================================================================================================
1   Ana Torres           8.0   8.0   8.0   8.0   8.0 |    40.0 | Horario estándar
2   Carlos Rojas         9.0   8.5   9.0   8.0   9.0 |    43.5 | Sobretiempo
3   María Gómez          7.0   8.0   7.5   8.0   6.0 |    36.5 | Horario estándar
4   Jorge Pérez         10.0   8.0   8.0   9.0   7.0 |    42.0 | Sobretiempo
================================================================================================
```

## 👨‍💻 Autor

* **Estudiante:** Luis Fernando Sabi Timana
* **Actividad:** Fase 5 – Evaluación Final POA (Problema 5)
* **Lenguaje:** Python
