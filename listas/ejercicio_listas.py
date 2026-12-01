lista_numeros = [10,45,55,76]
print(lista_numeros[3])
print(f"El numero mas pequeño de la lista es {lista_numeros[0]} y el grandes es {lista_numeros[3]}")

lista_colores = ["rojo", "azul", "verde", "amarillo"]
lista_colores.insert(0,"gris")
lista_colores.append("rosa")
lista_colores.insert(3,"naranja")

print(lista_colores)
print(lista_colores[1][2])

lista_colores.pop(1)
lista_colores.pop(4)
lista_colores.pop(4)


print(lista_colores)

lista_duplicada = lista_colores.copy()
print(lista_duplicada)

lista_numeros = [10,45,360,10,10,10,46,67,45,10,10,43,10,65,10,10]
lista_numeros.sort(reverse=True)
print(lista_numeros)