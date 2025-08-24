# tipos de datos primitivos:

# edad = 18 # int
# altura = 1.80 # float
# nombre = "Santiago" # string
# es_mayor = True # Boolean


# condicional...

# es una expresion que califica el estado de una proposicion y ejecuta una rama del codigo dependiento del estado booleano de esa proposicion.

# clasificar el estado de un pedido segun su codigo:
# 1: "recibido"
# 2: "Preparado"
# 3: "Despachado"
# otro: "Desconocido"

# if condicion:
#     # ejecuta el codigo que pongamos aca
# else:
#     # lo que pasa si es falso.


# if condicion_matizada:
#     # ejecuta si es verdadero
# elif condicion_2:
#     # ejecuta si esta condicion es verdadera
# else:
#     # ejecuta si ninguna condicion se cumple

# definir como le fue a un alumno segun sus notas:

# nota = float(input("Hey, como te fue en el examen de ese cucho... : "))

# if nota >= 4.0:
#     print("Le gane a ese perro")
# else:
#     print("Me tire la nota.")


n = float(input("Ingrese una nota para dictaminar el rango: "))

if n < 0 or n > 5:
    print("dato invalido")
else:
    if n >= 4.6:
        print("Sobresaliente")
    else:
        if n >= 4:
            print("Alto")
        elif n >= 3:
            print("Basico")
        else:
            print("Bajo")



!(!(!P))
P = True
