# Evaluación Final POA – Problema 5: Control y Clasificación de Horas Semanales

Solución desarrollada en **Python** para el cálculo del total de horas trabajadas durante la semana laboral por cada integrante de un equipo y la clasificación automática de su jornada laboral.

---

## 📋 Descripción del Problema

Una matriz registra las horas trabajadas por un equipo de **4 recursos** durante la semana laboral con la siguiente estructura:

```text
[Nombre del recurso, Lunes, Martes, Miércoles, Jueves, Viernes]
```

### Reglas de Negocio
* **Cálculo semanal:** Sumar las horas registradas de lunes a viernes para cada recurso.
* **Clasificación de jornada:**
  * Si el total de horas semanales es **mayor a 40** (`> 40`), se clasifica como **`Sobretiempo`**.
  * Si el total de horas semanales **no excede las 40 horas** (`<= 40`), se clasifica como **`Horario estándar`**.
* **Salida:** Mostrar en consola el nombre del recurso, el total de horas semanales trabajadas y la clasificación de su jornada.

---

## 📂 Estructura del Repositorio

```text
├── control_horas_semanales.py   # Código fuente principal con la solución modular
└── README.md                    # Documentación del proyecto
```

---

## ⚙️ Requisitos y Ejecución

### Requisitos previos
* **Python 3.10** o superior instalado en el sistema (no requiere librerías externas).

### Pasos para ejecutar el programa

1. Clona este repositorio o descarga el archivo `control_horas_semanales.py`:
   ```bash
   git clone [https://github.com/TU_USUARIO/TU_REPOSITORIO.git](https://github.com/fsabicgsunidosflorencia-oss/programa-python/edit/main/README.md)
  

2. Ejecuta el script desde la terminal:
   ```bash
   python control_horas_semanales.py
   ```
   *(En algunos sistemas puede ser `python3 control_horas_semanales.py`)*

---

## 🖥️ Ejemplo de Salida

Al ejecutar el programa con los datos de prueba configurados en la matriz, se obtiene el siguiente resultado:

```text
==============================================================
RECURSO                TOTAL HORAS    JORNADA LABORAL
==============================================================
Ana Torres             40.0           Horario estándar
Carlos Rojas           43.5           Sobretiempo
María Gómez            36.5           Horario estándar
Jorge Pérez            42.0           Sobretiempo
==============================================================
```

---

## 👨‍💻 Autor

* **Estudiante:** Luis Fernando Sabi Timana
* **Actividad:** Fase 5 – Evaluación Final POA (Problema 5)
* **Lenguaje:** Python
