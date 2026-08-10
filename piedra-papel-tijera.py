jugador1 = input("Hola jugador 1 Que elijes? Piedra, papel o tijera?: ")
jugador2 = input("Hola jugador 2 Que elijes? Piedra, papel o tijera?: ")

if(jugador1) == jugador2:
    print("Ha sido un empate")
elif(jugador1 == "piedra" and jugador2 == "tijera") or (jugador1 == "papel" and jugador2 == "piedra") or (jugador1 == "tijera" and jugador2 == "papel"):
    print("ha ganado el jugador 1")
else:
    print("ha ganado el jugador 2")