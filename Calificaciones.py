from functools import reduce

Estudiante = tuple[str, tuple[float, ...]]
Resultado = tuple[str, float, str]


def calcularProm(notas: tuple[float, ...]) -> float:
    return reduce(lambda total, nota: total + nota, notas, 0.0) / len(notas)


def crearClasif(umbral: float):
    return lambda prom: "Aprobado" if prom >= umbral else "Reprobado"


def procesarEst(clasificar, estudiante: Estudiante) -> Resultado:
    nombre, notas = estudiante
    prom = calcularProm(notas)
    return nombre, round(prom, 2), clasificar(prom)


def procesarGrupo(
    estudiantes: tuple[Estudiante, ...], umbral: float = 7.0
) -> tuple[Resultado, ...]:
    clasificar = crearClasif(umbral)
    return tuple(map(lambda est: procesarEst(clasificar, est), estudiantes))


def filtrarEstado(
    resultados: tuple[Resultado, ...], estado: str
) -> tuple[Resultado, ...]:
    return tuple(filter(lambda res: res[2] == estado, resultados))


def promGrupal(resultados: tuple[Resultado, ...]) -> float:
    total = reduce(lambda suma, res: suma + res[1], resultados, 0.0)
    return round(total / len(resultados), 2)


def unirCodigos(
    codigos: tuple[str, ...], resultados: tuple[Resultado, ...]
) -> tuple[tuple[str, Resultado], ...]:
    return tuple(zip(codigos, resultados))


def crearMensaje(registro: tuple[str, Resultado]) -> str:
    codigo, (nombre, prom, estado) = registro
    return f"{nombre} ({codigo}): promedio {prom:.2f} - {estado}"


def main() -> None:
    estudiantes = (
        ("Axel", (9.0, 8.5, 9.5)),
        ("Elkin", (6.0, 7.0, 5.5)),
        ("Alex", (7.5, 8.0, 7.0)),
        ("Jeisson", (4.5, 6.0, 5.0)),
        ("Luis", (10.0, 9.5, 9.0)),
    )

    codigos = ("EST-001", "EST-002", "EST-003", "EST-004", "EST-005")

    resultados = procesarGrupo(estudiantes)
    aprobados = filtrarEstado(resultados, "Aprobado")
    reprobados = filtrarEstado(resultados, "Reprobado")
    registros = unirCodigos(codigos, resultados)

    print("\nCalificaciones finales\n")
    print(*map(crearMensaje, registros), sep="\n")
    print("\nResumen")
    print(f"Promedio grupal: {promGrupal(resultados):.2f}")
    print(f"Aprobaron: {len(aprobados)}")
    print(f"Reprobaron: {len(reprobados)}")
    print(f"Total: {len(resultados)}")


if __name__ == "__main__":
    main()