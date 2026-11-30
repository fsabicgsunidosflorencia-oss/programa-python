UMBRAL_HORAS_SEMANALES = 40
CANTIDAD_RECURSOS = 4
DIAS_LABORALES = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes"]


def pedir_horas_dia(nombre: str, dia: str) -> float:
    """Solicita y valida un valor numérico no negativo de horas para un día."""
    while True:
        entrada = input(f"  Ingrese las horas trabajadas el {dia} para {nombre}: ").strip()
        try:
            horas = float(entrada.replace(",", "."))
            if horas < 0:
                print("  [Error] Las horas no pueden ser negativas. Intente nuevamente.")
                continue
            return horas
        except ValueError:
            print("  [Error] Debe ingresar un valor numérico válido (ej. 8 o 8.5).")


def crear_matriz_interactiva() -> list[list]:
    """Construye la matriz de 4 recursos con formato [Nombre, Lun, Mar, Mie, Jue, Vie]."""
    matriz = []
    print(f"\n--- REGISTRO INICIAL DE {CANTIDAD_RECURSOS} RECURSOS ---")
    for i in range(1, CANTIDAD_RECURSOS + 1):
        while True:
            nombre = input(f"\nNombre del recurso #{i}: ").strip()
            if nombre:
                break
            print("  [Error] El nombre no puede estar vacío.")

        horas_semana = [pedir_horas_dia(nombre, dia) for dia in DIAS_LABORALES]
        matriz.append([nombre] + horas_semana)
    return matriz


def evaluar_recurso(recurso: list) -> tuple[str, float, str]:
    """
    Calcula el total de horas semanales de una fila de la matriz
    y clasifica su jornada laboral.
    """
    nombre = recurso[0]
    total_horas = sum(recurso[1:])
    clasificacion = (
        "Sobretiempo" if total_horas > UMBRAL_HORAS_SEMANALES else "Horario estándar"
    )
    return nombre, total_horas, clasificacion


def mostrar_reporte(matriz: list[list]) -> None:
    """Muestra el detalle diario, el total semanal y la clasificación de cada recurso."""
    print("\n" + "=" * 96)
    print(
        f"{'#':<3} {'RECURSO':<18} {'LUN':>5} {'MAR':>5} {'MIÉ':>5} {'JUE':>5} {'VIE':>5} | "
        f"{'TOTAL':>7} | {'CLASIFICACIÓN'}"
    )
    print("=" * 96)
    for idx, fila in enumerate(matriz, start=1):
        nombre, total_horas, clasificacion = evaluar_recurso(fila)
        lun, mar, mie, jue, vie = fila[1:]
        print(
            f"{idx:<3} {nombre:<18} {lun:>5.1f} {mar:>5.1f} {mie:>5.1f} {jue:>5.1f} {vie:>5.1f} | "
            f"{total_horas:>7.1f} | {clasificacion}"
        )
    print("=" * 96)


def modificar_recurso(matriz: list[list]) -> None:
    """Permite editar el nombre o las horas de cualquiera de los recursos registrados."""
    mostrar_reporte(matriz)
    while True:
        opcion = input(
            f"\nSeleccione el número del recurso a modificar (1-{len(matriz)}) o '0' para volver: "
        ).strip()
        if opcion == "0":
            return
        if opcion.isdigit() and 1 <= int(opcion) <= len(matriz):
            indice = int(opcion) - 1
            break
        print("  [Error] Selección inválida.")

    fila = matriz[indice]
    print(f"\nEditando a: {fila[0]}")
    print("  1. Cambiar nombre y todas las horas de la semana")
    print("  2. Cambiar solo las horas de un día específico")
    print("  3. Cambiar solo el nombre del recurso")

    sub_opcion = input("Elija una opción (1-3): ").strip()

    if sub_opcion == "1":
        while True:
            nuevo_nombre = input("Nuevo nombre del recurso: ").strip()
            if nuevo_nombre:
                break
            print("  [Error] El nombre no puede estar vacío.")
        nuevas_horas = [pedir_horas_dia(nuevo_nombre, dia) for dia in DIAS_LABORALES]
        matriz[indice] = [nuevo_nombre] + nuevas_horas
        print("  [OK] Recurso actualizado correctamente.")

    elif sub_opcion == "2":
        for i, dia in enumerate(DIAS_LABORALES, start=1):
            print(f"  {i}. {dia} (actual: {fila[i]} h)")
        dia_sel = input("Seleccione el número del día (1-5): ").strip()
        if dia_sel.isdigit() and 1 <= int(dia_sel) <= 5:
            dia_idx = int(dia_sel)
            fila[dia_idx] = pedir_horas_dia(fila[0], DIAS_LABORALES[dia_idx - 1])
            print("  [OK] Horas del día actualizadas.")
        else:
            print("  [Error] Día inválido.")

    elif sub_opcion == "3":
        while True:
            nuevo_nombre = input("Nuevo nombre del recurso: ").strip()
            if nuevo_nombre:
                fila[0] = nuevo_nombre
                print("  [OK] Nombre actualizado.")
                break
            print("  [Error] El nombre no puede estar vacío.")
    else:
        print("  [Error] Opción no válida.")


def main() -> None:
    matriz_horas = [
        ["Ana Torres", 8.0, 8.0, 8.0, 8.0, 8.0],      # 40.0 h -> Horario estándar
        ["Carlos Rojas", 9.0, 8.5, 9.0, 8.0, 9.0],  # 43.5 h -> Sobretiempo
        ["María Gómez", 7.0, 8.0, 7.5, 8.0, 6.0],   # 36.5 h -> Horario estándar
        ["Jorge Pérez", 10.0, 8.0, 8.0, 9.0, 7.0],  # 42.0 h -> Sobretiempo
    ]

    while True:
        print("\n=== CONTROL DE HORAS SEMANALES (PROBLEMA 5) ===")
        print("1. Ver reporte y clasificación de jornada")
        print("2. Ingresar usuario los 4 recursos y sus horas")
        print("3. Modificar un usuario o sus horas trabajadas")
        print("4. Salir")

        opcion = input("Seleccione una opción (1-4): ").strip()

        if opcion == "1":
            mostrar_reporte(matriz_horas)
        elif opcion == "2":
            matriz_horas = crear_matriz_interactiva()
            mostrar_reporte(matriz_horas)
        elif opcion == "3":
            modificar_recurso(matriz_horas)
            mostrar_reporte(matriz_horas)
        elif opcion == "4":
            print("Programa finalizado.")
            break
        else:
            print("[Error] Opción no válida. Elija entre 1 y 4.")


if __name__ == "__main__":
    main()
input("\nPresiona la tecla Enter para salir...")
