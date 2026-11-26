def combatir(personaje, enemigo):
    ronda = 1
    max_rondas = 15
    print(
        f"\nComienza el combate entre "
        f"{personaje.nombre} y {enemigo.nombre}\n"
    )
    while (
        personaje.vida > 0
        and enemigo.vida > 0
        and ronda <= max_rondas
    ):
        print(f"===== RONDA {ronda} =====")
        danio_personaje = personaje.fuerza_total()
        enemigo.vida -= danio_personaje
        print(
            f"{personaje.nombre} golpea "
            f"por {danio_personaje}"
        )
        if enemigo.vida <= 0:
            print(
                f"{enemigo.nombre} ha sido derrotado"
            )
            personaje.ganar_experiencia(
                enemigo.experiencia
            )
            personaje.ganar_oro(
                enemigo.oro
            )
            return
        danio_enemigo = enemigo.fuerza
        personaje.vida -= danio_enemigo
        print(
            f"{enemigo.nombre} golpea "
            f"por {danio_enemigo}"
        )
        if personaje.vida <= 0:
            print(
                f"{personaje.nombre} ha sido derrotado"
            )
            return
        print(
            f"Vida {personaje.nombre}: "
            f"{personaje.vida}"
        )
        print(
            f"Vida {enemigo.nombre}: "
            f"{enemigo.vida}"
        )
        ronda += 1
    print("\nSe alcanzó el límite de rondas")
    if personaje.vida > enemigo.vida:
        print(
            f"{personaje.nombre} gana "
            f"por puntos"
        )
    elif enemigo.vida > personaje.vida:
        print(
            f"{enemigo.nombre} gana "
            f"por puntos"
        )
    else:
        print(
            "El combate terminó empatado"
        )
    
    
    # def critico(personaje, enemigo):
    # def esquivar(personaje, enemigo):
    # def bloquear(personaje, enemigo):









#def mostrar_vida(personaje):
#
#    print(
#        f"{personaje.nombre} "
#        f"tiene {personaje.vida} de vida"
#    )




# Mas adelante aca iria:
# atacar()
# esquivar()
# golpe_critico()