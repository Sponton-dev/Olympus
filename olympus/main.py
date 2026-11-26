from personajes.personaje import Personaje
from datos.crear_enemigos import lobo, bandido
from combate.combate import combatir

from datos.crear_items import (
    espada_hierro,
    casco_romano,
    armadura_imperial
)

hercules = Personaje("Hércules")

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
    "armadura"
)

hercules.mostrar_personaje()
print(f"Poder: {hercules.poder_total()}")

hercules.ganar_experiencia(50)
hercules.ganar_oro(20)
hercules.ganar_experiencia(70)
hercules.ganar_oro(50)
hercules.entrenar("fuerza", 4)
hercules.entrenar("habilidad", 1)
hercules.entrenar("carisma", 3)

combatir(hercules, bandido)
