from personajes.personaje import Personaje
from datos.crear_enemigos import lobo, bandido
from datos.crear_personaje import hercules
from combate.combate import combatir

from datos.crear_items import (
    espada_hierro,
    casco_romano,
    armadura_imperial
)



hercules.equipar(
    espada_hierro,
    "arma"
)

hercules.equipar(
    casco_romano,
    "casco"
)

hercules.equipar(
    armadura_imperial,
    "pechera"
)

hercules.mostrar_personaje()

hercules.ganar_experiencia(50)
hercules.ganar_oro(20)
hercules.ganar_experiencia(70)
hercules.ganar_oro(50)
hercules.mostrar_stats()
hercules.mostrar_costos_entrenamiento()
hercules.entrenar("fuerza")
hercules.entrenar("fuerza")
hercules.entrenar("fuerza")
hercules.entrenar("fuerza")
hercules.entrenar("habilidad")
hercules.entrenar("carisma")
hercules.mostrar_stats()
hercules.mostrar_costos_entrenamiento()
combatir(hercules, bandido)
