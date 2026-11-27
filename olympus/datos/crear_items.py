from items.equipamiento import Equipamiento


espada_hierro = Equipamiento(
    nombre="Espada de Hierro",
    slot="arma",
    bonificaciones={
        "daño": 15,
        "fuerza": 3,
        "habilidad": 2
    }
)

casco_romano = Equipamiento(
    nombre="Casco Romano",
    slot="casco",
    bonificaciones={
        "fuerza": 1,
        "vitalidad": 3
    }
)

armadura_imperial = Equipamiento(
    nombre="Armadura Imperial",
    slot="armadura",
    bonificaciones={
        "agilidad": 6,
        "carisma": 4
    }
)

anillo = Equipamiento(
    nombre="Anillo del Guerrero",
    slot="anillo",
    bonificaciones={
        "fuerza": 5,
        "habilidad": 3,
        "agilidad": 2,
        "daño": 3
    }
)