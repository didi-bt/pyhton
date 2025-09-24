import random 
usuario = input("escribe tu respuesta:")
lista1 = ["piedra", "papel", "tijeras"]
portatil = random.choice(lista1)

def manos():
    if portatil == "piedra" and usuario == "tijeras":
        print('portatil gana')
    elif portatil == "papel" and usuario == "piedra":
        print('portatil gana')
    elif portatil == "tijeras" and usuario == "papel":
        print('portatil gana')
    elif usuario == "piedra" and portatil == "tijeras":
        print('usuario gana')
    elif usuario == "papel" and portatil == "piedra":
        print('usuario gana')
    elif usuario == "tijeras" and portatil == "papel":
        print('Usuario gana')
    else: 
        print("nadie gana")
        
    