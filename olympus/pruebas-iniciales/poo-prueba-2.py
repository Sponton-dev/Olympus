class Item:
    def __init__(
        self,
        nombre,
        fuerza=0,
        habilidad=0,
        agilidad=0,
        vitalidad=0,
        inteligencia=0,
        carisma=0
    ):
        self.nombre = nombre

        self.fuerza = fuerza
        self.habilidad = habilidad
        self.agilidad = agilidad
        self.vitalidad = vitalidad
        self.inteligencia = inteligencia
        self.carisma = carisma


class Arma(Item):
    def __init__(
        self,
        nombre,
        danio,
        fuerza=0,
        habilidad=0,
        agilidad=0
    ):
        super().__init__(
            nombre,
            fuerza,
            habilidad,
            agilidad
        )

        self.danio = danio


class Personaje:

    def __init__(self, nombre):

        self.nombre = nombre
        self.vida = 100

        # Estadísticas base
        self.fuerza = 10
        self.habilidad = 10
        self.agilidad = 10
        self.vitalidad = 10
        self.inteligencia = 10
        self.carisma = 10

        # Slots de equipamiento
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
            print(f"{self.nombre} equipó {item.nombre} en {slot}")
        else:
            print("Slot inválido")

    def obtener_items_equipados(self):

        items = []

        for item in self.equipamiento.values():

            if item is not None:
                items.append(item)

        return items

    def fuerza_total(self):

        total = self.fuerza

        for item in self.obtener_items_equipados():
            total += item.fuerza

        return total

    def habilidad_total(self):

        total = self.habilidad

        for item in self.obtener_items_equipados():
            total += item.habilidad

        return total

    def agilidad_total(self):

        total = self.agilidad

        for item in self.obtener_items_equipados():
            total += item.agilidad

        return total

    def vitalidad_total(self):

        total = self.vitalidad

        for item in self.obtener_items_equipados():
            total += item.vitalidad

        return total

    def mostrar_equipo(self):

        print("\n=== EQUIPAMIENTO ===")

        for slot, item in self.equipamiento.items():

            if item is not None:
                print(f"{slot}: {item.nombre}")
            else:
                print(f"{slot}: vacío")

    def mostrar_estadisticas(self):

        print("\n=== ESTADÍSTICAS ===")
        print(f"Nombre: {self.nombre}")
        print(f"Vida: {self.vida}")
        print(f"Fuerza: {self.fuerza_total()}")
        print(f"Habilidad: {self.habilidad_total()}")
        print(f"Agilidad: {self.agilidad_total()}")
        print(f"Vitalidad: {self.vitalidad_total()}")


# ===================================
# CREACIÓN DE OBJETOS
# ===================================

espada = Arma(
    "Espada Imperial",
    danio=15,
    fuerza=5
)

casco = Item(
    "Casco Romano",
    vitalidad=3
)

armadura = Item(
    "Armadura del César",
    vitalidad=8,
    fuerza=2
)

anillo = Item(
    "Anillo de Agilidad",
    agilidad=4
)

amuleto = Item(
    "Amuleto del Guerrero",
    fuerza=2,
    habilidad=3
)

# ===================================
# PERSONAJE
# ===================================

hercules = Personaje("Hércules")

hercules.equipar(espada, "arma")
hercules.equipar(casco, "casco")
hercules.equipar(armadura, "armadura")
hercules.equipar(anillo, "anillo1")
hercules.equipar(amuleto, "amuleto")

# ===================================
# MOSTRAR INFORMACIÓN
# ===================================

hercules.mostrar_equipo()
hercules.mostrar_estadisticas()