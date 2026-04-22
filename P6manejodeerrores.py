#brayan borrego huerta
# Manejo de error al dividir entre cero
try:
    a = int(input("Ingresa el numerador: "))
    b = int(input("Ingresa el denominador: "))
    resultado = a / b
    print("Resultado:", resultado)
except ZeroDivisionError:
    print("Error: No se puede dividir entre cero.")
