from functools import reduce # Necesario para la Kata 17


# DEFINICIÓN DE CLASES

class ListaVaciaError(Exception):
    """
    Excepción personalizada para manejar listas vacías.
    """
    def __init__(self, mensaje="La lista proporcionada no puede estar vacía."):
        self.mensaje = mensaje
        super().__init__(self.mensaje)



# RESOLUCIÓN DE KATAS


# Kata 1: Escribe una función que reciba una cadena de texto como parámetro y 
# devuelva un diccionario con las frecuencias de cada letra en la cadena. 
# Los espacios no deben ser considerados.
def frecuencia_letras(cadena: str) -> dict:
    frecuencias = {}
    cadena_sin_espacios = cadena.replace(" ", "")
    for letra in cadena_sin_espacios:
        # get() busca la letra; si no existe, devuelve 0 por defecto y le suma 1
        frecuencias[letra] = frecuencias.get(letra, 0) + 1
    return frecuencias


# Kata 2: Dada una lista de números, obtén una nueva lista con el doble de cada 
# valor. Usa la función map().
def doblar_valores(numeros: list) -> list:
    # map() aplica la función lambda (multiplicar por 2) a cada elemento
    return list(map(lambda x: x * 2, numeros))


# Kata 3: Escribe una función que tome una lista de palabras y una palabra 
# objetivo como parámetros. La función debe devolver una lista con todas las 
# palabras de la lista original que contengan la palabra objetivo.
def buscar_palabra(lista_palabras: list, objetivo: str) -> list:
    return [palabra for palabra in lista_palabras if objetivo in palabra]


# Kata 4: Genera una función que calcule la diferencia entre los valores de dos 
# listas. Usa la función map().
def diferencia_listas(lista1: list, lista2: list) -> list:
    # map() puede recibir múltiples iterables. La lambda toma un elemento de cada uno.
    return list(map(lambda x, y: x - y, lista1, lista2))


# Kata 5: Escribe una función que tome una lista de números como parámetro y un 
# valor opcional nota_aprobado (por defecto 5).
def evaluar_notas(notas: list, nota_aprobado: float = 5.0) -> tuple:
    if not notas:
        return (0.0, "suspenso")
    media = sum(notas) / len(notas)
    estado = "aprobado" if media >= nota_aprobado else "suspenso"
    return (media, estado)


# Kata 6: Escribe una función que calcule el factorial de un número de manera recursiva.
def factorial(n: int) -> int:
    # La recursividad requiere un "caso base" para evitar un bucle infinito.
    # Aquí el caso base es cuando n llega a 0 o 1.
    if n <= 1:
        return 1
    # Caso recursivo: n se multiplica por el factorial del número anterior.
    return n * factorial(n - 1)


# Kata 7: Genera una función que convierta una lista de tuplas a una lista de 
# strings. Usa la función map().
def tuplas_a_strings(lista_tuplas: list) -> list:
    # Convertimos cada tupla entera a su representación en string.
    return list(map(str, lista_tuplas))


# Kata 8: Escribe un programa que pida al usuario dos números e intente dividirlos. 
# Maneja excepciones y muestra un mensaje.
def division_segura():
    try:
        num1 = float(input("Introduce el dividendo: "))
        num2 = float(input("Introduce el divisor: "))
        resultado = num1 / num2
    except ValueError:
        print("Error: Debes ingresar valores numéricos.")
    except ZeroDivisionError:
        print("Error: No es posible dividir entre cero.")
    except Exception as e:
        print(f"Error inesperado: {e}")
    else:
        # El bloque 'else' se ejecuta solo si el bloque 'try' tuvo éxito.
        print(f"División exitosa. El resultado es: {resultado}")


# Kata 9: Escribe una función que tome una lista de nombres de mascotas y devuelva 
# una nueva lista excluyendo ciertas mascotas prohibidas. Usa filter().
def filtrar_mascotas(mascotas: list) -> list:
    prohibidas = ["Mapache", "Tigre", "Serpiente Pitón", "Cocodrilo", "Oso"]
    # filter() deja pasar solo aquellos elementos donde la lambda devuelve True
    return list(filter(lambda m: m not in prohibidas, mascotas))


# Kata 10: Escribe una función que reciba una lista de números y calcule su promedio. 
# Si la lista está vacía, lanza una excepción personalizada.
def promedio_estricto(numeros: list) -> float:
    try:
        if len(numeros) == 0:
            raise ListaVaciaError() # Excepcion propia
        return sum(numeros) / len(numeros)
    except ListaVaciaError as e:
        print(f"Excepción manejada: {e}")
        return 0.0


# Kata 11: Escribe un programa que pida al usuario que introduzca su edad. 
# Maneja las excepciones adecuadamente (no numérico, rango 0-120).
def solicitar_edad():
    try:
        edad = int(input("Introduce tu edad: "))
        if edad < 0 or edad > 120:
            # ValueError si está fuera de rango
            raise ValueError("La edad debe estar entre 0 y 120 años.")
        print(f"Edad registrada: {edad}")
    except ValueError as e:
        print(f"Entrada inválida: {e}")


# Kata 12: Genera una función que, al recibir una frase, devuelva una lista con 
# la longitud de cada palabra. Usa la función map().
def longitud_palabras(frase: str) -> list:
    # split() separa la frase en palabras por los espacios
    return list(map(len, frase.split()))


# Kata 13: Genera una función que, para un conjunto de caracteres, devuelva una 
# lista de tuplas con cada letra en mayúsculas y minúsculas. Letras no repetidas. Usa map().
def tuplas_mayus_minus(caracteres: str) -> list:
    # set() elimina los duplicados de la cadena original
    caracteres_unicos = set(caracteres.replace(" ", ""))
    return list(map(lambda c: (c.upper(), c.lower()), caracteres_unicos))


# Kata 14: Crea una función que retorne las palabras de una lista que comiencen 
# con una letra en específico. Usa la función filter().
def palabras_por_letra(palabras: list, letra: str) -> list:
    # Usamos lower() en ambos lados para que la búsqueda no sea sensible a mayúsculas
    return list(filter(lambda p: p.lower().startswith(letra.lower()), palabras))


# Kata 15: Crea una función lambda que sume 3 a cada número de una lista dada.
# Se asigna la función lambda a una variable para cumplir el enunciado.
sumar_tres = lambda lista: list(map(lambda x: x + 3, lista))


# Kata 16: Escribe una función que tome una cadena de texto y un número entero n 
# y devuelva una lista de palabras más largas que n. Usa filter().
def palabras_largas(texto: str, n: int) -> list:
    return list(filter(lambda p: len(p) > n, texto.split()))


# Kata 17: Crea una función que tome una lista de dígitos y devuelva el número 
# correspondiente. Usa la función reduce().
def digitos_a_numero(digitos: list) -> int:
    # Toma los dos primeros elementos (a,b), aplica la lambda,
    # y el resultado se convierte en el nuevo 'a' para el siguiente elemento 'b'.
    return reduce(lambda a, b: a * 10 + b, digitos)


# Kata 18: Escribe un programa en Python que cree una lista de diccionarios con 
# información de estudiantes y use filter para extraer aquellos con calificación >= 90.
def estudiantes_excelentes():
    estudiantes = [
        {"nombre": "Ana", "edad": 20, "calificacion": 95},
        {"nombre": "Luis", "edad": 22, "calificacion": 85},
        {"nombre": "Marta", "edad": 21, "calificacion": 92},
        {"nombre": "Pedro", "edad": 23, "calificacion": 70}
    ]
    aprobados = list(filter(lambda est: est["calificacion"] >= 90, estudiantes))
    return aprobados


# Kata 19: Crea una función lambda que filtre los números impares de una lista dada.
filtrar_impares = lambda lista: list(filter(lambda x: x % 2 != 0, lista))


# Kata 20: Para una lista con elementos de tipo integer y string, obtén una nueva 
# lista solo con los valores int. Usa la función filter().
def solo_enteros(lista_mixta: list) -> list:
    # isinstance verifica si el elemento pertenece a la clase int.
    # Excluimos bool porque los booleanos son una subclase de int.
    return list(filter(lambda x: isinstance(x, int) and not isinstance(x, bool), lista_mixta))




# (Pruebas de todas las Katas)
if __name__ == "__main__":
    print("=== INICIANDO PRUEBAS DE KATAS ===\n")

    # Kata 1
    print("Kata 1 (Frecuencia letras):", frecuencia_letras("anita lava la tina"))

    # Kata 2
    print("Kata 2 (Doblar valores):", doblar_valores([10, 20, 30]))

    # Kata 3
    print("Kata 3 (Buscar palabra):", buscar_palabra(["programacion", "programa", "codigo", "pro"], "pro"))

    # Kata 4
    print("Kata 4 (Diferencia listas):", diferencia_listas([10, 20, 30], [2, 5, 10]))

    # Kata 5
    print("Kata 5 (Evaluar notas):", evaluar_notas([4, 6, 5, 3, 7])) 
    print("Kata 5 (Evaluar notas - vacío):", evaluar_notas([]))

    # Kata 6
    print("Kata 6 (Factorial recursivo):", factorial(6)) # 720

    # Kata 7
    print("Kata 7 (Tuplas a strings):", tuplas_a_strings([(1, 2), ("a", "b"), (True, False)]))

    # Kata 9
    mascotas_lista = ["Perro", "Tigre", "Gato", "Oso", "Loro"]
    print("Kata 9 (Filtrar mascotas):", filtrar_mascotas(mascotas_lista))

    # Kata 10
    print("Kata 10 (Promedio estricto - con datos):", promedio_estricto([10, 20, 30]))
    print("Kata 10 (Promedio estricto - lista vacía):")
    promedio_estricto([]) # Esto imprimirá el mensaje de la excepción personalizada

    # Kata 12
    print("Kata 12 (Longitud palabras):", longitud_palabras("Aprender Python es genial"))

    # Kata 13
    print("Kata 13 (Tuplas mayús/minús):", tuplas_mayus_minus("Python"))

    # Kata 14
    lista_compras = ["Manzana", "pera", "Melon", "platano", "Mandarina"]
    print("Kata 14 (Palabras por letra 'm'):", palabras_por_letra(lista_compras, "m"))

    # Kata 15
    print("Kata 15 (Lambda sumar 3):", sumar_tres([1, 2, 3, 4]))

    # Kata 16
    print("Kata 16 (Palabras largas > 4):", palabras_largas("el veloz murcielago hindu comia feliz", 4))

    # Kata 17
    print("Kata 17 (Dígitos a número):", digitos_a_numero([9, 8, 7, 6]))

    # Kata 18
    print("Kata 18 (Estudiantes excelentes):", estudiantes_excelentes())

    # Kata 19
    print("Kata 19 (Filtrar impares):", filtrar_impares([1, 2, 3, 4, 5, 6, 7, 8, 9]))

    # Kata 20
    lista_mixta = [1, "texto", 3.14, 42, True, "hola", 7]
    print("Kata 20 (Solo enteros):", solo_enteros(lista_mixta))

    print("\n=== PRUEBAS AUTOMÁTICAS FINALIZADAS ===")

    
    # KATAS INTERACTIVAS (Para probarlas, quita el '#')
    
    # print("\n--- Probando Kata 8 (División Segura) ---")
    # division_segura()
    
    # print("\n--- Probando Kata 11 (Solicitar Edad) ---")
    # solicitar_edad()