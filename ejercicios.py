
from functools import reduce
import math


# =============================================================================

class ListaVaciaError(Exception):
    """Excepción personalizada para manejar listas vacías."""
    def __init__(self, mensaje="La lista proporcionada no puede estar vacía."):
        self.mensaje = mensaje
        super().__init__(self.mensaje)

# -----------------------------------------------------------------------------
# Kata 34: Crea la clase Arbol
# Define un árbol genérico con un tronco y ramas como atributos.
# Métodos disponibles: crecer_tronco, nueva_rama, crecer_ramas, quitar_rama, info_arbol.
# -----------------------------------------------------------------------------
class Arbol:
    def __init__(self):
        self.tronco = 1
        self.ramas = []

    def crecer_tronco(self):
        self.tronco += 1

    def nueva_rama(self):
        self.ramas.append(1)

    def crecer_ramas(self):
        self.ramas = [rama + 1 for rama in self.ramas]

    def quitar_rama(self, posicion: int):
        if 0 <= posicion < len(self.ramas):
            self.ramas.pop(posicion)
        else:
            print("Error: La posición de la rama no existe.")

    def info_arbol(self) -> str:
        return f"Arbol(Tronco: {self.tronco}, Número de ramas: {len(self.ramas)}, Longitudes: {self.ramas})"

# -----------------------------------------------------------------------------
# Kata 35: Crea la clase UsuarioBanco
# Representa a un usuario de un banco con su nombre, saldo y si tiene o no cuenta corriente.
# Métodos: retirar_dinero, transferir_dinero, agregar_dinero.
# -----------------------------------------------------------------------------
class UsuarioBanco:
    def __init__(self, nombre: str, saldo: float, cuenta_corriente: bool):
        self.nombre = nombre
        self.saldo = saldo
        self.cuenta_corriente = cuenta_corriente

    def retirar_dinero(self, cantidad: float):
        if cantidad > self.saldo:
            raise ValueError(f"Error: Saldo insuficiente para {self.nombre}.")
        self.saldo -= cantidad

    def agregar_dinero(self, cantidad: float):
        self.saldo += cantidad

    def transferir_dinero(self, origen: 'UsuarioBanco', cantidad: float):
        origen.retirar_dinero(cantidad)
        self.agregar_dinero(cantidad)



# -----------------------------------------------------------------------------
# Kata 1: Escribe una función que reciba una cadena de texto como parámetro y 
# devuelva un diccionario con las frecuencias de cada letra en la cadena. 
# Los espacios no deben ser considerados.
# -----------------------------------------------------------------------------
def frecuencia_letras(cadena: str) -> dict:
    frecuencias = {}
    cadena_sin_espacios = cadena.replace(" ", "")
    for letra in cadena_sin_espacios:
        frecuencias[letra] = frecuencias.get(letra, 0) + 1
    return frecuencias

# -----------------------------------------------------------------------------
# Kata 2: Dada una lista de números, obtén una nueva lista con el doble de cada 
# valor. Usa la función map().
# -----------------------------------------------------------------------------
def doblar_valores(numeros: list) -> list:
    return list(map(lambda x: x * 2, numeros))

# -----------------------------------------------------------------------------
# Kata 3: Escribe una función que tome una lista de palabras y una palabra 
# objetivo como parámetros. La función debe devolver una lista con todas las 
# palabras de la lista original que contengan la palabra objetivo.
# -----------------------------------------------------------------------------
def buscar_palabra(lista_palabras: list, objetivo: str) -> list:
    return [palabra for palabra in lista_palabras if objetivo in palabra]

# -----------------------------------------------------------------------------
# Kata 4: Genera una función que calcule la diferencia entre los valores de dos 
# listas. Usa la función map().
# -----------------------------------------------------------------------------
def diferencia_listas(lista1: list, lista2: list) -> list:
    return list(map(lambda x, y: x - y, lista1, lista2))

# -----------------------------------------------------------------------------
# Kata 5: Escribe una función que tome una lista de números como parámetro y un 
# valor opcional nota_aprobado (por defecto 5). La función debe calcular la media
# de los números y determinar si es mayor o igual que nota_aprobado ("aprobado" 
# o "suspenso"). La función debe devolver una tupla (media, estado).
# -----------------------------------------------------------------------------
def evaluar_notas(notas: list, nota_aprobado: float = 5.0) -> tuple:
    if not notas:
        return (0.0, "suspenso")
    media = sum(notas) / len(notas)
    estado = "aprobado" if media >= nota_aprobado else "suspenso"
    return (media, estado)

# -----------------------------------------------------------------------------
# Kata 6: Escribe una función que calcule el factorial de un número de manera 
# recursiva.
# -----------------------------------------------------------------------------
def factorial(n: int) -> int:
    if n <= 1:
        return 1
    return n * factorial(n - 1)

# -----------------------------------------------------------------------------
# Kata 7: Genera una función que convierta una lista de tuplas a una lista de 
# strings. Usa la función map().
# -----------------------------------------------------------------------------
def tuplas_a_strings(lista_tuplas: list) -> list:
    return list(map(str, lista_tuplas))

# -----------------------------------------------------------------------------
# Kata 8: Escribe un programa que pida al usuario dos números e intente dividirlos. 
# Si ingresa un valor no numérico o intenta dividir por cero, maneja esas 
# excepciones y muestra un mensaje indicando si la división fue exitosa o no.
# -----------------------------------------------------------------------------
def division_segura():
    try:
        num1 = float(input("Introduce el dividendo: "))
        num2 = float(input("Introduce el divisor: "))
        resultado = num1 / num2
    except ValueError:
        print("Error: Debes ingresar valores numéricos.")
    except ZeroDivisionError:
        print("Error: No es posible dividir entre cero.")
    else:
        print(f"División exitosa. El resultado es: {resultado}")

# -----------------------------------------------------------------------------
# Kata 9: Escribe una función que tome una lista de nombres de mascotas y devuelva 
# una nueva lista excluyendo ciertas mascotas prohibidas en España 
# (Mapache, Tigre, Serpiente Pitón, Cocodrilo, Oso). Usa filter().
# -----------------------------------------------------------------------------
def filtrar_mascotas(mascotas: list) -> list:
    prohibidas = ["Mapache", "Tigre", "Serpiente Pitón", "Cocodrilo", "Oso"]
    return list(filter(lambda m: m not in prohibidas, mascotas))

# -----------------------------------------------------------------------------
# Kata 10: Escribe una función que reciba una lista de números y calcule su 
# promedio. Si la lista está vacía, lanza una excepción personalizada y maneja 
# el error adecuadamente.
# -----------------------------------------------------------------------------
def promedio_estricto(numeros: list) -> float:
    try:
        if len(numeros) == 0:
            raise ListaVaciaError()
        return sum(numeros) / len(numeros)
    except ListaVaciaError as e:
        print(f"Excepción manejada: {e}")
        return 0.0

# -----------------------------------------------------------------------------
# Kata 11: Escribe un programa que pida al usuario que introduzca su edad. 
# Si ingresa un valor no numérico o fuera del rango (0 - 120), maneja las 
# excepciones adecuadamente.
# -----------------------------------------------------------------------------
def solicitar_edad():
    try:
        edad = int(input("Introduce tu edad: "))
        if edad < 0 or edad > 120:
            raise ValueError("La edad debe estar entre 0 y 120 años.")
        print(f"Edad registrada: {edad}")
    except ValueError as e:
        print(f"Entrada inválida: {e}")

# -----------------------------------------------------------------------------
# Kata 12: Genera una función que, al recibir una frase, devuelva una lista con 
# la longitud de cada palabra. Usa la función map().
# -----------------------------------------------------------------------------
def longitud_palabras(frase: str) -> list:
    return list(map(len, frase.split()))

# -----------------------------------------------------------------------------
# Kata 13: Genera una función que, para un conjunto de caracteres, devuelva una 
# lista de tuplas con cada letra en mayúsculas y minúsculas. Las letras no 
# pueden estar repetidas. Usa la función map().
# -----------------------------------------------------------------------------
def tuplas_mayus_minus(caracteres: str) -> list:
    caracteres_unicos = set(caracteres.replace(" ", ""))
    return list(map(lambda c: (c.upper(), c.lower()), caracteres_unicos))

# -----------------------------------------------------------------------------
# Kata 14: Crea una función que retorne las palabras de una lista que comiencen 
# con una letra en específico. Usa la función filter().
# -----------------------------------------------------------------------------
def palabras_por_letra(palabras: list, letra: str) -> list:
    return list(filter(lambda p: p.lower().startswith(letra.lower()), palabras))

# -----------------------------------------------------------------------------
# Kata 15: Crea una función lambda que sume 3 a cada número de una lista dada.
# -----------------------------------------------------------------------------
sumar_tres = lambda lista: list(map(lambda x: x + 3, lista))

# -----------------------------------------------------------------------------
# Kata 16: Escribe una función que tome una cadena de texto y un número entero n 
# como parámetros y devuelva una lista de todas las palabras que sean más 
# largas que n. Usa la función filter().
# -----------------------------------------------------------------------------
def palabras_largas(texto: str, n: int) -> list:
    return list(filter(lambda p: len(p) > n, texto.split()))

# -----------------------------------------------------------------------------
# Kata 17: Crea una función que tome una lista de dígitos y devuelva el número 
# correspondiente. Por ejemplo, [5,7,2] corresponde a 572. Usa reduce().
# -----------------------------------------------------------------------------
def digitos_a_numero(digitos: list) -> int:
    return reduce(lambda a, b: a * 10 + b, digitos)

# -----------------------------------------------------------------------------
# Kata 18: Escribe un programa en Python que cree una lista de diccionarios con 
# información de estudiantes y use filter para extraer a los estudiantes con 
# una calificación mayor o igual a 90.
# -----------------------------------------------------------------------------
def estudiantes_excelentes():
    estudiantes = [
        {"nombre": "Ana", "edad": 20, "calificacion": 95},
        {"nombre": "Luis", "edad": 22, "calificacion": 85},
        {"nombre": "Marta", "edad": 21, "calificacion": 92},
        {"nombre": "Pedro", "edad": 23, "calificacion": 70}
    ]
    aprobados = list(filter(lambda est: est["calificacion"] >= 90, estudiantes))
    return aprobados

# -----------------------------------------------------------------------------
# Kata 19: Crea una función lambda que filtre los números impares de una lista.
# -----------------------------------------------------------------------------
filtrar_impares = lambda lista: list(filter(lambda x: x % 2 != 0, lista))

# -----------------------------------------------------------------------------
# Kata 20: Para una lista con elementos de tipo integer y string, obtén una nueva 
# lista solo con los valores int. Usa la función filter().
# -----------------------------------------------------------------------------
def solo_enteros(lista_mixta: list) -> list:
    return list(filter(lambda x: isinstance(x, int) and not isinstance(x, bool), lista_mixta))

# -----------------------------------------------------------------------------
# Kata 21: Crea una función que calcule el cubo de un número dado mediante 
# una función lambda.
# -----------------------------------------------------------------------------
cubo_numero = lambda x: x ** 3

# -----------------------------------------------------------------------------
# Kata 22: Dada una lista numérica, obtén el producto total de los valores. 
# Usa la función reduce().
# -----------------------------------------------------------------------------
def producto_total(numeros: list) -> float:
    if not numeros: return 0
    return reduce(lambda x, y: x * y, numeros)

# -----------------------------------------------------------------------------
# Kata 23: Concatena una lista de palabras. Usa la función reduce().
# -----------------------------------------------------------------------------
def concatenar_palabras(palabras: list) -> str:
    if not palabras: return ""
    return reduce(lambda x, y: x + " " + y, palabras)

# -----------------------------------------------------------------------------
# Kata 24: Calcula la diferencia total en los valores de una lista. Usa reduce().
# -----------------------------------------------------------------------------
def diferencia_total(numeros: list) -> float:
    if not numeros: return 0
    return reduce(lambda x, y: x - y, numeros)

# -----------------------------------------------------------------------------
# Kata 25: Crea una función que cuente el número de caracteres en una cadena 
# de texto dada.
# -----------------------------------------------------------------------------
def contar_caracteres(texto: str) -> int:
    return len(texto)

# -----------------------------------------------------------------------------
# Kata 26: Crea una función lambda que calcule el resto de la división entre 
# dos números dados.
# -----------------------------------------------------------------------------
resto_division = lambda x, y: x % y

# -----------------------------------------------------------------------------
# Kata 27: Crea una función que calcule el promedio de una lista de números.
# -----------------------------------------------------------------------------
def promedio_lista(numeros: list) -> float:
    return sum(numeros) / len(numeros) if numeros else 0.0

# -----------------------------------------------------------------------------
# Kata 28: Crea una función que busque y devuelva el primer elemento duplicado 
# en una lista dada.
# -----------------------------------------------------------------------------
def primer_duplicado(lista: list):
    vistos = set()
    for elemento in lista:
        if elemento in vistos:
            return elemento
        vistos.add(elemento)
    return None

# -----------------------------------------------------------------------------
# Kata 29: Crea una función que convierta una variable en una cadena de texto 
# y enmascare todos los caracteres con el carácter '#' excepto los últimos cuatro.
# -----------------------------------------------------------------------------
def enmascarar_variable(variable) -> str:
    texto = str(variable)
    if len(texto) <= 4:
        return texto
    return "#" * (len(texto) - 4) + texto[-4:]

# -----------------------------------------------------------------------------
# Kata 30: Crea una función que determine si dos palabras son anagramas, es decir, 
# si están formadas por las mismas letras pero en diferente orden.
# -----------------------------------------------------------------------------
def son_anagramas(palabra1: str, palabra2: str) -> bool:
    p1_limpia = palabra1.replace(" ", "").lower()
    p2_limpia = palabra2.replace(" ", "").lower()
    return sorted(p1_limpia) == sorted(p2_limpia)

# -----------------------------------------------------------------------------
# Kata 31: Crea una función que solicite al usuario ingresar una lista de nombres 
# y luego un nombre para buscar. Si está en la lista, imprime un mensaje; 
# de lo contrario, lanza una excepción.
# -----------------------------------------------------------------------------
def buscar_nombre_interactivo():
    entrada = input("Introduce una lista de nombres separados por coma: ")
    nombres = [nombre.strip() for nombre in entrada.split(",")]
    objetivo = input("Introduce el nombre a buscar: ").strip()
    
    if objetivo in nombres:
        print(f"¡Encontrado! {objetivo} está en la lista.")
    else:
        raise ValueError(f"El nombre '{objetivo}' no se encuentra en la lista.")

# -----------------------------------------------------------------------------
# Kata 32: Crea una función que tome un nombre completo y una lista de empleados, 
# busque el nombre en la lista y devuelva el puesto. De lo contrario, devuelve 
# un mensaje indicando que no trabaja aquí.
# -----------------------------------------------------------------------------
def buscar_empleado(nombre_completo: str, empleados: list) -> str:
    for empleado in empleados:
        if empleado.get("nombre") == nombre_completo:
            return empleado.get("puesto")
    return "La persona no trabaja aquí."

# -----------------------------------------------------------------------------
# Kata 33: Crea una función lambda que sume elementos correspondientes de 
# dos listas dadas.
# -----------------------------------------------------------------------------
sumar_listas = lambda l1, l2: list(map(lambda x, y: x + y, l1, l2))

# -----------------------------------------------------------------------------
# Kata 36: Crea una función procesar_texto que procese un texto según la opción 
# especificada: contar_palabras, reemplazar_palabras o eliminar_palabra.
# -----------------------------------------------------------------------------
def procesar_texto(texto: str, opcion: str, *args):
    def contar_palabras(t):
        frecuencias = {}
        for palabra in t.split():
            frecuencias[palabra] = frecuencias.get(palabra, 0) + 1
        return frecuencias

    def reemplazar_palabras(t, p_original, p_nueva):
        return t.replace(p_original, p_nueva)

    def eliminar_palabra(t, p_eliminar):
        return t.replace(p_eliminar, "").replace("  ", " ").strip()

    if opcion == "contar":
        return contar_palabras(texto)
    elif opcion == "reemplazar" and len(args) == 2:
        return reemplazar_palabras(texto, args[0], args[1])
    elif opcion == "eliminar" and len(args) == 1:
        return eliminar_palabra(texto, args[0])
    else:
        return "Opción o argumentos no válidos."

# -----------------------------------------------------------------------------
# Kata 37: Genera un programa que nos indique si es de noche, de día o de tarde 
# según la hora proporcionada por el usuario.
# -----------------------------------------------------------------------------
def hora_del_dia():
    try:
        hora = int(input("Introduce la hora (0 - 23): "))
        if 6 <= hora < 12:
            print("Es de día.")
        elif 12 <= hora < 20:
            print("Es de tarde.")
        elif (20 <= hora <= 23) or (0 <= hora < 6):
            print("Es de noche.")
        else:
            print("Hora no válida.")
    except ValueError:
        print("Debes ingresar un número entero.")

# -----------------------------------------------------------------------------
# Kata 38: Escribe un programa que determine qué calificación en texto tiene 
# un alumno según su calificación numérica (0-69 insuficiente, 70-79 bien, 
# 80-89 muy bien, 90-100 excelente).
# -----------------------------------------------------------------------------
def calificacion_texto(nota: float) -> str:
    if 0 <= nota <= 69:
        return "insuficiente"
    elif 70 <= nota <= 79:
        return "bien"
    elif 80 <= nota <= 89:
        return "muy bien"
    elif 90 <= nota <= 100:
        return "excelente"
    else:
        return "Calificación fuera de rango."

# -----------------------------------------------------------------------------
# Kata 39: Escribe una función que tome dos parámetros: figura ("rectangulo", 
# "circulo" o "triangulo") y datos (tupla con los datos para calcular el área).
# -----------------------------------------------------------------------------
def area_figura(figura: str, datos: tuple) -> float:
    if figura == "rectangulo" and len(datos) == 2:
        return datos[0] * datos[1]
    elif figura == "triangulo" and len(datos) == 2:
        return (datos[0] * datos[1]) / 2
    elif figura == "circulo" and len(datos) == 1:
        return math.pi * (datos[0] ** 2)
    else:
        raise ValueError("Figura no reconocida o datos incompletos.")

# -----------------------------------------------------------------------------
# Kata 40: Escribe un programa en Python que utilice condicionales para determinar 
# el monto final de una compra en una tienda en línea, después de aplicar 
# un descuento (precio original, preguntar si hay cupón, valor del cupón...).
# -----------------------------------------------------------------------------
def calcular_descuento_tienda():
    try:
        precio_original = float(input("Introduce el precio original del artículo: "))
        tiene_cupon = input("¿Tienes un cupón de descuento? (si/no): ").strip().lower()
        
        if tiene_cupon in ["si", "sí"]:
            valor_cupon = float(input("Introduce el valor del descuento: "))
            if valor_cupon > 0:
                precio_final = precio_original - valor_cupon
                print(f"Descuento aplicado. El precio final es: {max(0, precio_final)}")
            else:
                print("El valor del cupón no es válido. Precio final:", precio_original)
        elif tiene_cupon == "no":
            print(f"No se aplican descuentos. El precio final es: {precio_original}")
        else:
            print("Respuesta no reconocida. Se cobrará el precio original:", precio_original)
            
    except ValueError:
        print("Error: Has introducido un valor no numérico.")


#Pruebas de las katas de py
if __name__ == "__main__":
    print("Pruebas de las katas de python\n")

    print("Kata 1:", frecuencia_letras("anita lava la tina"))
    print("Kata 2:", doblar_valores([10, 20, 30]))
    print("Kata 3:", buscar_palabra(["programacion", "programa", "codigo", "pro"], "pro"))
    print("Kata 4:", diferencia_listas([10, 20, 30], [2, 5, 10]))
    print("Kata 5:", evaluar_notas([4, 6, 5, 3, 7]))
    print("Kata 6:", factorial(6))
    print("Kata 7:", tuplas_a_strings([(1, 2), ("a", "b"), (True, False)]))
    
    mascotas_lista = ["Perro", "Tigre", "Gato", "Oso", "Loro"]
    print("Kata 9:", filtrar_mascotas(mascotas_lista))
    print("Kata 10:", promedio_estricto([10, 20, 30]))
    
    print("Kata 12:", longitud_palabras("Aprender Python es genial"))
    print("Kata 13:", tuplas_mayus_minus("Python"))
    
    lista_compras = ["Manzana", "pera", "Melon", "platano", "Mandarina"]
    print("Kata 14:", palabras_por_letra(lista_compras, "m"))
    print("Kata 15:", sumar_tres([1, 2, 3, 4]))
    print("Kata 16:", palabras_largas("el veloz murcielago hindu comia feliz", 4))
    print("Kata 17:", digitos_a_numero([9, 8, 7, 6]))
    print("Kata 18:", estudiantes_excelentes())
    print("Kata 19:", filtrar_impares([1, 2, 3, 4, 5, 6, 7, 8, 9]))
    
    lista_mixta = [1, "texto", 3.14, 42, True, "hola", 7]
    print("Kata 20:", solo_enteros(lista_mixta))
    
    print("Kata 21:", cubo_numero(3))
    print("Kata 22:", producto_total([2, 3, 4]))
    print("Kata 23:", concatenar_palabras(["Hola", "mundo", "Python"]))
    print("Kata 24:", diferencia_total([100, 20, 10]))
    print("Kata 25:", contar_caracteres("Programacion"))
    print("Kata 26:", resto_division(10, 3))
    print("Kata 27:", promedio_lista([10, 20, 30, 40]))
    print("Kata 28:", primer_duplicado([1, 2, 3, 2, 4]))
    print("Kata 29:", enmascarar_variable("1234567890"))
    print("Kata 30:", son_anagramas("Roma", "Amor"))
    
    bd_empleados = [{"nombre": "Ana Rosa", "puesto": "Desarrolladora"}, {"nombre": "Luis Gil", "puesto": "Analista"}]
    print("Kata 32:", buscar_empleado("Ana Rosa", bd_empleados))
    print("Kata 33:", sumar_listas([1, 2, 3], [10, 20, 30]))

    print("\n--- Kata 34 (Arbol) ---")
    mi_arbol = Arbol()                     
    mi_arbol.crecer_tronco()               
    mi_arbol.nueva_rama()                  
    mi_arbol.crecer_ramas()                
    mi_arbol.nueva_rama()                  
    mi_arbol.nueva_rama()
    mi_arbol.quitar_rama(2)                
    print(mi_arbol.info_arbol())           

    print("\n--- Kata 35 (UsuarioBanco) ---")
    alicia = UsuarioBanco("Alicia", 100, True)   
    bob = UsuarioBanco("Bob", 50, True)          
    bob.agregar_dinero(20)                       
    try:
        alicia.transferir_dinero(bob, 80)
    except Exception as e:
        print(f"Excepción capturada en la transferencia: {e}")
    alicia.retirar_dinero(50)                    
    print(f"Saldo final -> Alicia: {alicia.saldo}, Bob: {bob.saldo}")

    print("\n--- Kata 36 (Procesar Texto) ---")
    texto_prueba = "hola mundo hola python"
    print("Contar:", procesar_texto(texto_prueba, "contar"))
    print("Reemplazar:", procesar_texto(texto_prueba, "reemplazar", "hola", "adios"))
    print("Eliminar:", procesar_texto(texto_prueba, "eliminar", "mundo"))

    print("\n--- Kata 38 (Calificación) ---")
    print("Nota 85:", calificacion_texto(85))

    print("\n--- Kata 39 (Áreas) ---")
    print("Área Triángulo:", area_figura("triangulo", (10, 5)))
    print("Área Círculo:", round(area_figura("circulo", (3,)), 2))

    print("Esto eran pruebas automaticas, para continuar con las q se debe interactuar descoemnte el codigo de abajo del archivo uno a uno")

   #Katas interactivas(no descomentar esta linea)
    # print("\n--- Probando Kata 8 (División Segura) ---")
    # division_segura()
    
    # print("\n--- Probando Kata 11 (Solicitar Edad) ---")
    # solicitar_edad()

    # print("\n--- Probando Kata 31 (Buscar Nombre) ---")
    # buscar_nombre_interactivo()

    # print("\n--- Probando Kata 37 (Hora del día) ---")
    # hora_del_dia()

    # print("\n--- Probando Kata 40 (Tienda en línea) ---")
    # calcular_descuento_tienda()