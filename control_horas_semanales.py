UMBRAL_HORAS_SEMANALES = 40
DIAS_LABORALES = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes"]


def validar_y_calcular_horas(recurso: list) -> tuple[str, float, str]:
    """
    Recibe un registro con formato [Nombre, Lun, Mar, Mie, Jue, Vie],
    calcula el total de horas semanales y clasifica la jornada laboral.
    """
    if not isinstance(recurso, list) or len(recurso) != 6:
        raise ValueError(
            "Cada fila debe tener el formato: [Nombre, Lunes, Martes, Miércoles, Jueves, Viernes]"
        )

    nombre = str(recurso[0]).strip()
    horas_dias = recurso[1:]

    for dia, valor in zip(DIAS_LABORALES, horas_dias):
        if isinstance(valor, bool) or not isinstance(valor, (int, float)):
            raise ValueError(f"Valor inválido para {nombre} el día {dia}: {valor}")
        if valor < 0:
            raise ValueError(f"Las horas no pueden ser negativas para {nombre} el día {dia}: {valor}")

    total_horas = sum(horas_dias)
    clasificacion = (
        "Sobretiempo" if total_horas > UMBRAL_HORAS_SEMANALES else "Horario estándar"
    )
    return nombre, total_horas, clasificacion


def procesar_matriz_horas(matriz: list[list]) -> list[dict]:
    """Procesa toda la matriz de recursos y retorna los resultados estructurados."""
    resultados = []
    for fila in matriz:
        nombre, total_horas, clasificacion = validar_y_calcular_horas(fila)
        resultados.append({
            "nombre": nombre,
            "total_horas": total_horas,
            "clasificacion": clasificacion,
        })
    return resultados


def mostrar_reporte(resultados: list[dict]) -> None:
    """Imprime en consola el nombre, total de horas semanales y clasificación."""
    print("=" * 62)
    print(f"{'RECURSO':<22} {'TOTAL HORAS':<14} {'JORNADA LABORAL'}")
    print("=" * 62)
    for item in resultados:
        print(
            f"{item['nombre']:<22} {item['total_horas']:<14.1f} {item['clasificacion']}"
        )
    print("=" * 62)


def main() -> None:
    # Matriz con 4 recursos: [Nombre, Lunes, Martes, Miércoles, Jueves, Viernes]
    matriz_horas = [
        ["Ana Torres", 8, 8, 8, 8, 8],        # Total: 40.0 -> Horario estándar
        ["Carlos Rojas", 9, 8.5, 9, 8, 9],    # Total: 43.5 -> Sobretiempo
        ["María Gómez", 7, 8, 7.5, 8, 6],     # Total: 36.5 -> Horario estándar
        ["Jorge Pérez", 10, 8, 8, 9, 7],      # Total: 42.0 -> Sobretiempo
    ]

    resultados = procesar_matriz_horas(matriz_horas)
    mostrar_reporte(resultados)


if __name__ == "__main__":
    main()