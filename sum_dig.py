def sum_dig(num):
    suma = 0
    while num > 0:
        dig = num % 10
        suma += dig
        num = num // 10
    return suma

num = int(input("Ingrese el número: "))

res = sum_dig(num)

print(f"El resultado es: {res}")
