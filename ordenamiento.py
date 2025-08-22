def orden(arr):
    arr1 = arr[:]  
    n = len(arr1)
    for i in range(1, n):
        key = arr1[i]
        j = i - 1
        while j >= 0 and key < arr1[j]:
            arr1[j + 1] = arr1[j]
            j -= 1
        arr1[j + 1] = key
    return arr1

arr = list(map(int, input("Ingrese su arreglo separado por espacios: ").split()))

print("Arreglo ordenado:", orden(arr))
