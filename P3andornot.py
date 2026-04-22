#brayan borrego huerta
# Ejemplo de operadores lógicos
edad = int(input("Ingresa tu edad: "))
tiene_ine = input("¿Tienes INE? (s/n): ")

if edad >= 18 and tiene_ine == "s":
    print("Puedes votar.")
elif edad >= 18 or tiene_ine == "s":
    print("Cumples parcialmente los requisitos.")
else:
    print("No puedes votar.")

# Ejemplo con NOT
es_estudiante = True
if not es_estudiante:
    print("No eres estudiante.")
else:
    print("Eres estudiante.")
