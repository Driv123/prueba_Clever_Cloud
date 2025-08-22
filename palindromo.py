def palindromo(palabra):
    palbra = palabra.lower()
    palabra = palabra.replace(" ","")
    palabra = palbra.replace("á","a")
    palabra = palbra.replace("é","e")
    palabra = palbra.replace("í","i")
    palabra = palbra.replace("ó","o")
    palabra = palbra.replace("ú","u")

    a = 0
    b = len(palabra) - 1

    for i in range (0,len(palabra)):
        if palabra[a] == palabra[b]:
            a += 1
            b -= 1
        else:
            return False
    return True

    


palabra = input("Ingrese su palabra: ")
print(palindromo(palabra))