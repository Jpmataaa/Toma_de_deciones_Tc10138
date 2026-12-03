import numpy as np
from material import recursos, consejo


def guardar_resultado(modo, mejor_opcion, puntaje):  # guardan los datos en el archivo de historial_decisiones
    with open("historial_decisiones.txt", "a", encoding="utf-8") as archivo:  # abre el archivo en modo append sin borrar lo anterior
        archivo.write(f"Modo: {modo}, mejor opcion: {mejor_opcion}, puntaje: {puntaje:.2f}\n")


def evaluar_categorias(opciones, puntajes_beneficio, puntajes_riesgo, categorias):
    # evalúa las categorías con el promedio de los puntajes de beneficio y riesgo para determinar la mejor opción
    balance_total_cat = np.zeros(len(opciones))

    for categoria, columnas in categorias.items():
        # selecciona solo las preguntas de la categoría actual
        prom_beneficio = puntajes_beneficio[:, columnas].mean(axis=1)
        prom_riesgo = puntajes_riesgo[:, columnas].mean(axis=1)
        balance_cat = prom_beneficio - prom_riesgo

        print(f"Evaluacion por categoria: {categoria}")
        for i in range(len(opciones)):
            print(
                f"{opciones[i]}: Beneficio: {prom_beneficio[i]:.2f}, "
                f"Riesgo: {prom_riesgo[i]:.2f}, Balance: {balance_cat[i]:.2f}"
            )

        balance_total_cat = balance_total_cat + balance_cat

    prom_balance = balance_total_cat / len(categorias)

    print("Resultados finales por categoria")
    for i in range(len(opciones)):
        print(f"{opciones[i]} -> Balance promedio: {prom_balance[i]:.2f}")

    # calcula el promedio general y retorna la opción con mayor balance
    mejor = np.argmax(prom_balance)  # busca el balance más alto
    mejor_opcion = opciones[mejor]
    puntaje_mejor = float(prom_balance[mejor])
    print(f"La opción que más conviene es: {mejor_opcion}, por su balance general que es {puntaje_mejor:.2f}")

    return mejor_opcion, puntaje_mejor


def operaciones(N):
    preguntas = [
        "¿Qué tanto cambiará mi día a día en los próximos 10 días con esta decisión?",
        "¿Qué tan claro y positivo se verá este paso en 10 meses si sigo adelante?",
        "¿Qué tanta importancia conservará esto en mi vida dentro de 10 años?",
        "¿Qué tanto refleja esta opción quién soy y lo que quiero de verdad?",
        "¿Qué tanto me hará aprender y avanzar este camino?",
        "¿Qué tanto me pesaría no haberlo intentado si decido no hacerlo?",
        "¿Qué tanta calma y claridad mental me dará esta opción?",
        "¿Qué tanta libertad y control sobre mi tiempo conservaré o ganaré?",
        "¿Qué tan favorable es el impacto de esto en mis relaciones cercanas?",
        "¿Qué tan fuerte y clara es mi corazonada inicial a favor de esto?",
        "¿Qué tan aceptable es lo que dejo de hacer al elegir esto?",
        "¿Qué tan fácil me recuperaré si esta decisión sale mal?",
    ]
    categorias = {
        "Tiempo y proyección": [0, 1, 2],
        "Identidad y direccion": [3, 4, 5],
        "Bienestar y autonomía": [6, 7, 8],  # diccionario para separar las preguntas como categorías
        "Decisión y resiliencia": [9, 10, 11],
    }
    opciones = []

    for i in range(N):
        opcion = input(f"Dame tu opcion num:{i+1}: ").strip()
        opciones.append(opcion)  # guarda las opciones y las agrega a la lista

    puntajes_beneficio = np.zeros((len(opciones), len(preguntas)))  # crea la matriz de beneficio
    for i in range(len(opciones)):
        for j in range(len(preguntas)):
            print(opciones[i], preguntas[j])  # recorre la matriz para guardar los puntajes
            puntaje = int(input("Dame el puntaje (del 1 al 10) de beneficio que le asignas a esta pregunta: "))
            while puntaje < 1 or puntaje > 10:  # asegura que sea un número del 1 al 10
                print("Opcion no valida")
                puntaje = int(input("Dame el puntaje de nuevo: "))
            puntajes_beneficio[i, j] = puntaje

    puntajes_riesgo = np.zeros((len(opciones), len(preguntas)))  # crea la matriz de riesgo
    for i in range(len(opciones)):
        for j in range(len(preguntas)):
            print(opciones[i], preguntas[j])
            puntaje = int(input("Dame el puntaje (del 1 al 10) de riesgo que le asignas a esta pregunta: "))
            while puntaje < 1 or puntaje > 10:
                print("Opcion no valida")
                puntaje = int(input("Dame el puntaje de nuevo: "))
            puntajes_riesgo[i, j] = puntaje

    mejor_opcion, puntaje_mejor = evaluar_categorias(
        opciones, puntajes_beneficio, puntajes_riesgo, categorias
    )  # recibe el valor retornado por evaluar_categorias
    guardar_resultado("Detallada por categorias", mejor_opcion, puntaje_mejor)
    print("Resultado guardado en historial_decisiones.txt")
    return mejor_opcion, puntaje_mejor


def leer_historial(nombre_archivo="historial_decisiones.txt"):
    try:
        with open(nombre_archivo, "r", encoding="utf-8") as archivo:
            lineas = [linea.strip() for linea in archivo if linea.strip()]
        return lineas
    except FileNotFoundError:
        return []


def main():
    print("Bienvenido al programa para toma correcta de deciones")
    print("Que quieres hacer hoy?")
    ejecutando = True

    while ejecutando:
        hacer_hoy = int(
            input(
                "Selecciona 1 si quieres acceder a los recursos psicologicos, 2 si quieres ayuda para tomar una decision, "
                "3 galleta de la fortuna, 4 si quieres leer los registros, 5 si quieres salir: "
            )
        )
        if hacer_hoy <= 5 and hacer_hoy > 0:
            match hacer_hoy:
                case 1:
                    lista = recursos()
                    for indice, item in enumerate(lista, start=1):
                        print(f"{indice}. {item}")
                case 2:
                    entrada = input("Cuantas opciones quieres evaluar: ")
                    if entrada.isdigit() and int(entrada) >= 2:
                        operaciones(int(entrada))
                    else:
                        print("Debes escribir un número entero de 2 o más")
                case 3:
                    texto_consejo = consejo()
                    print("Tu consejo es", texto_consejo)
                case 4:
                    registros = leer_historial()
                    if len(registros) == 0:
                        print("Aun no hay registros guardados en historial_decisiones.txt.")
                    else:
                        print("Historial de decisiones")
                        for num, registro in enumerate(registros, start=1):
                            print(f"{num}. {registro}")
                case 5:
                    ejecutando = False
        else:
            print("valor no valido")


main()
    
    
