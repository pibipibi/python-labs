# # seleccionar tres programas que ya hayamos hecho, convertirlos en funcion ponerlos en menu y llamarlos por su nombre 
# def vocales():
# nombre=input("ingrese su nombre")
# catvocas=0
# cons=0
# for i in nombre:
# if i in "aeiou":
#     catvocas+=1
# elif i== "":
#     print()
# else:
#     cons+=1
# vocales()

# print(f"la cantidad de vocales son:{catvocas}")
# print(f"la cantidad de consonantes son:{cons}")

# def promedio():
#  print ("ingrese 3 notas a promediar")
#  n1=int(input("ingrese su primer nota:"))
#  n2=int(input("ingrese su segunda nota:"))
#  n2=int(input("ingrese su tercera nota:"))
#  promedio= (n1+n2+n3)/3
#  print("su promedio final es:", promedio)
#  promedio()

# def aprobado():
#    notas=int(input(" ingrese la cantidad de notas a promediar"))
#    suma=0
#    for i in range(notas):
#       n=float(inout(f"ingrese la nota({i+1})"))
#       suma=suma+n
#       prom=suma/notas
#       print("el promedio de las notas es:", round (prom,1))
#    if prom>4:
#       print ("el alumno ha aprobado")
#    else: 
#       print("el alumno ha reprobado")
#       aprobado()

# op=0

# while op!=4:
#     print ("1.-vocales")
#     print ("2.-promedio")
#     print ("3.-aprobado")
#     print ("4.- salir")
#     print ("seleccione una opcion ")
#     op=int(input())
#     match op:
#       case 1: 
#        vocales()
#       case 2:  
#        promedio()
#       case 3:   
#         aprobado()   
#       case 4:    
#             print("saliendo")
#       case  _:    
#             print("opcion invalida")