num1 = float(input("Ingrese un numero: "))
num2 = float(input("Ingrese otro numero: "))

print("Suma:", num1 + num2)
print("Resta:", num1 - num2)
print("Multiplicación:", num1 * num2)

if num2 != 0:
    print("División:", num1 / num2)
    print("División entera:", num1 // num2)
    print("Residuo:", num1 % num2)
else:
    print("No se puede dividir entre cero.")

print("Potencia:", num1 ** num2)