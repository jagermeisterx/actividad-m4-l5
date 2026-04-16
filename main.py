# 1. Captura básica de errores
print("=== División de números ===")
try:
    a = float(input("Ingresa el primer número: "))
    b = float(input("Ingresa el segundo número: "))
    resultado = a / b
 
# 2. Múltiples excepciones
except ZeroDivisionError:
    print("Error: no se puede dividir por cero.")
except ValueError:
    print("Error: debes ingresar solo números.")
else:
    print(f"Resultado: {resultado}")

#3. Excepciones personalizadas
class EdadInvalidaError(Exception):
    pass
 
def validar_edad(edad):
    if edad < 0:
        raise EdadInvalidaError("La edad no puede ser menor que 0.")
    print(f"Edad válida: {edad}")
 
print("\n=== Validación de edad ===")
try:
    validar_edad(-5)
except EdadInvalidaError as e:
    print(f"Error: {e}")
 
 
# 4. Limpieza de recursos
print("\n=== Simulación de archivo ===")
try:
    print("Abriendo archivo...")
    resultado = 10 / 0  # forzamos un error
except ZeroDivisionError:
    print("Error durante el proceso.")
finally:
    print("Cerrando archivo...")