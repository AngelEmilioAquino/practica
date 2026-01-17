# Práctica 1 – Algoritmos básicos en Python

print("Angel Aquino")

# 1. Verificar si una palabra es un palíndromo

#Este ejercicio fue nuestro primer parcial en introduccion a la programacion claro con otras cosas mas avanzada apartir de esto

def es_palindromo(texto):
    texto = texto.lower().replace(" ", "")
    return texto == texto[::-1] 

print("\n1. Palíndromo")
print(es_palindromo("radar"))        
print(es_palindromo("oso"))  
print(es_palindromo("python"))       

# 2. Contar vocales en una cadena

def contar_vocales(texto):
    vocales = "aeiou"
    contador = 0
    for letra in texto.lower():
        if letra in vocales:
            contador += 1
    return contador

print("\n2. Contar vocales")
print(contar_vocales("Angel Aquino"))

# 3. Número par o impar

def par_o_impar(numero):
    return "Par" if numero % 2 == 0 else "Impar"

print("\n3. Par o impar")
print(par_o_impar(10))
print(par_o_impar(7))

# 4. Encontrar el número mayor en una lista

def numero_mayor(lista):
    mayor = lista[0]
    for num in lista:
        if num > mayor:
            mayor = num
    return mayor

print("\n4. Número mayor")
print(numero_mayor([3, 7, 2, 9, 4]))

# 5. FizzBuzz

def fizzbuzz(n):
    for i in range(1, n + 1):
        if i % 3 == 0 and i % 5 == 0:
            print("FizzBuzz")
        elif i % 3 == 0:
            print("Fizz")
        elif i % 5 == 0:
            print("Buzz")
        else:
            print(i)

print("\n5. FizzBuzz")
fizzbuzz(15)

# 6. Invertir una cadena

def invertir_cadena(texto):
    return texto[::-1]

print("\n6. Invertir cadena")
print(invertir_cadena("Angel Aquino"))



# 7. Sumar números de una lista

def sumar_lista(lista):
    total = 0
    for num in lista:
        total += num
    return total

print("\n7. Suma de lista")
print(sumar_lista([1, 2, 3, 4, 5]))

print("Angel Emilio Aquino")