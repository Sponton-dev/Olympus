class Equipamiento:

    def __init__(
        self,
        nombre,
        fuerza,
        habilidad,
        agilidad,
        vitalidad,
        inteligencia,
        carisma
    ):
        self.nombre = nombre

        self.fuerza = fuerza
        self.habilidad = habilidad
        self.agilidad = agilidad
        self.vitalidad = vitalidad
        self.inteligencia = inteligencia
        self.carisma = carisma


class Personaje:

    def __init__(self, nombre):

        self.nombre = nombre
        self.vida = 100

        # estadísticas base
        self.fuerza = 10
        self.habilidad = 10
        self.agilidad = 10
        self.vitalidad = 10
        self.inteligencia = 10
        self.carisma = 10

        # equipamiento
        self.equipamiento = {
            "arma": None,
            "casco": None,
            "armadura": None,
            "guantes": None,
            "botas": None,
            "anillo1": None,
            "anillo2": None,
            "amuleto": None
        }

    def equipar(self, item, slot):

        if slot in self.equipamiento:

            self.equipamiento[slot] = item

            print(
                f"{self.nombre} equipó "
                f"{item.nombre} en {slot}"
            )

    def mostrar_equipamiento(self):

        print(f"\nEquipamiento de {self.nombre}")

        for slot in self.equipamiento:

            item = self.equipamiento[slot]

            if item is not None:
                print(f"{slot}: {item.nombre}")
            else:
                print(f"{slot}: vacío")

    def fuerza_total(self):

        total = self.fuerza

        for item in self.equipamiento.values():

            if item is not None:
                total += item.fuerza

        return total

    def vitalidad_total(self):

        total = self.vitalidad

        for item in self.equipamiento.values():

            if item is not None:
                total += item.vitalidad

        return total

    def mostrar_estadisticas(self):

        print(f"\nPersonaje: {self.nombre}")
        print(f"Vida: {self.vida}")
        print(f"Fuerza: {self.fuerza_total()}")
        print(f"Vitalidad: {self.vitalidad_total()}")


espada = Equipamiento(
    "Espada de Hierro", #nombre
    5,  # fuerza
    0,  # habilidad
    0,  # agilidad
    0,  # vitalidad
    0,  # inteligencia
    0   # carisma
)

casco = Equipamiento("Casco Romano", 0, 0, 0, 3, 0, 0)

armadura = Equipamiento("Armadura Imperial", 2, 0, 0, 8, 0, 0)

hercules = Personaje("Hércules")

hercules.equipar(espada, "arma")
hercules.equipar(casco, "casco")
hercules.equipar(armadura, "armadura")

hercules.mostrar_equipamiento()

hercules.mostrar_estadisticas()