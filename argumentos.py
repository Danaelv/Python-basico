'''
 Argumentos
 - Para utilizarlos, se ocupa importar la libreria sys
 - Se tiene que importar la libreria sys.
 - La lista sys.argv contiene los argumentos que ha pasado el usuario al programa.
 - Por ejemplo, sys.argv[1] seria el primer argumento.
 - Con len(sys.argv) podemos saber cuantos argumentos nos pasaron.
 - Los argumentos se pasan como string. Si deseamos capturar un numero, es necesario hacer
 un "cast", es decir, convertir el string al tipo de dato utilizado.
'''
#Este programa se corre de la siguiente manera: python argumentos.py nombre num1 num2
#nombre = nombre de la persona para el saludo
#num1 = un numero entero, num2 = un numero entero 

import sys

#Ejemplo 1 -- uso de len
if len(sys.argv)<4:
	print("Este programa se invoca como: python argumentos.py nombre num1 num2")
else:
	#Ejemplo 2 -- saludo personalizado

	nombre=sys.argv[1]
	print("Hola, "+nombre)

	#Ejemplo 3 -- sumar dos numeros enteros recibidos como argumentos

	#int(...) representa el cast (conversion) a entero
	a=int(sys.argv[2])
	b=int(sys.argv[3])

	suma=a+b
	print(suma)