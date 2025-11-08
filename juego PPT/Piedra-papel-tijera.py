nombre1 = input("¿Como se llama el jugador 1: ")
nombre2 = input("¿Como se llama el jugador 2: ")

jugador_1 = input("Hola jugador 1 ¿Que elijes? piedra, papel o tijera?: ")
jugador_2 = input("Hola jugador 2 ¿Que elijes? piedra, papel o tijera?: ")

if jugador_1== jugador_2:
    Print (" Ha sido empate!")
elif (jugador_1 =="piedra" and jugador_2== "tijera") or ( jugador_1 == "papel " and jugador_2 == "piedra") or ( jugador_1 == "tijera " and jugador_2 == "piedra"):
    Print("Ha gando: ", nombre1)
else:
    print("Ha ganado : " , nombre2)