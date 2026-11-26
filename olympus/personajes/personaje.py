class Personaje:

    def __init__(self, nombre):

        self.nombre = nombre
        self.vida = 100
        self.nivel = 1
        self.experiencia = 0
        self.experiencia_necesaria = 100
        self.oro = 100
        self.puntos_entrenamiento = 0

        self.fuerza = 10
        self.habilidad = 10
        self.agilidad = 10
        self.carisma = 10
        self.vitalidad = 10
        self.inteligencia = 10
        
        self.fuerza_max = 100
        self.habilidad_max = 100
        self.agilidad_max = 100
        self.carisma_max = 100
        self.vitalidad_max = 100
        self.inteligencia_max = 100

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
    
    def poder_total(self):
        return (
            self.fuerza_total()
            + self.habilidad_total()
            + self.agilidad_total()
            + self.carisma_total()
            + self.vitalidad_total()
            + self.inteligencia_total()
        ) / 6 + self.nivel * 10

    def equipar(self, item, slot):

        if slot in self.equipamiento:
            self.equipamiento[slot] = item

    def fuerza_total(self):

        total = self.fuerza

        for item in self.equipamiento.values():

            if item is not None:
                total += item.fuerza

        return total
    
    def habilidad_total(self):

        total = self.habilidad

        for item in self.equipamiento.values():

            if item is not None:
                total += item.habilidad

        return total
    
    def agilidad_total(self):
        total = self.agilidad
        for item in self.equipamiento.values():
            if item is not None:
                total += item.agilidad
        return total
    
    def carisma_total(self):
        total = self.carisma
        for item in self.equipamiento.values():
            if item is not None:
                total += item.carisma
        return total

    def vitalidad_total(self):
        total = self.vitalidad
        for item in self.equipamiento.values():
            if item is not None:
                total += item.vitalidad
        return total

    def inteligencia_total(self):
        total = self.inteligencia
        for item in self.equipamiento.values():
            if item is not None:
                total += item.inteligencia
        return total
    
    def ganar_experiencia(self, cantidad):
        self.experiencia += cantidad
        print(
            f"{self.nombre} ganó "
            f"{cantidad} puntos de experiencia."
        )
        self.subir_nivel()
    
    def subir_nivel(self):
        if self.experiencia >= self.experiencia_necesaria:
            self.experiencia -= self.experiencia_necesaria
            self.nivel += 1
            # aumenta las stats basicas al subir de nivel
            self.fuerza += 1
            self.habilidad += 1
            self.agilidad += 1
            self.carisma += 1
            self.vitalidad += 1
            self.inteligencia += 1
            # aumenta las stats maximas al subir de nivel
            self.fuerza_max += 5
            self.habilidad_max += 5
            self.agilidad_max += 5
            self.carisma_max += 5
            self.vitalidad_max += 5
            self.inteligencia_max += 5
            self.vida = 80 + (self.vitalidad_total() * 2)
            print(
                f"{self.nombre} ha subido "
                f"al nivel {self.nivel}"
                "\nSe han aumentado sus estadísticas básicas y máximas."
            )
    
    def ganar_oro(self, cantidad):
        self.oro += cantidad
        print(
            f"{self.nombre} ganó "
            f"{cantidad} monedas de oro."
        )
    
    def entrenar(self, stat, cantidad):
        if self.puntos_entrenamiento >= cantidad:
            if stat == "fuerza":
                if self.fuerza + cantidad <= self.fuerza_max:
                    self.fuerza += cantidad
                    self.puntos_entrenamiento -= cantidad
                    print(
                        f"{self.nombre} entrenó "
                        f"{cantidad} puntos de fuerza."
                    )
                else:
                    print(
                        f"{self.nombre} no puede entrenar "
                        f"más fuerza. Límite alcanzado."
                    )
            elif stat == "habilidad":
                if self.habilidad + cantidad <= self.habilidad_max:
                    self.habilidad += cantidad
                    self.puntos_entrenamiento -= cantidad
                    print(
                        f"{self.nombre} entrenó "
                        f"{cantidad} puntos de habilidad."
                    )
                else:
                    print(
                        f"{self.nombre} no puede entrenar "
                        f"más habilidad. Límite alcanzado."
                    )
            elif stat == "agilidad":
                if self.agilidad + cantidad <= self.agilidad_max:
                    self.agilidad += cantidad
                    self.puntos_entrenamiento -= cantidad
                    print(
                        f"{self.nombre} entrenó "
                        f"{cantidad} puntos de agilidad."
                    )
                else:
                    print(
                        f"{self.nombre} no puede entrenar "
                        f"más agilidad. Límite alcanzado."
                    )
            elif stat == "carisma":
                if self.carisma + cantidad <= self.carisma_max:
                    self.carisma += cantidad
                    self.puntos_entrenamiento -= cantidad
                    print(
                        f"{self.nombre} entrenó "
                        f"{cantidad} puntos de carisma."
                    )
                else:
                    print(
                        f"{self.nombre} no puede entrenar "
                        f"más carisma. Límite alcanzado."
                    )
            elif stat == "vitalidad":
                if self.vitalidad + cantidad <= self.vitalidad_max:
                    self.vitalidad += cantidad
                    self.puntos_entrenamiento -= cantidad
                    print(
                        f"{self.nombre} entrenó "
                        f"{cantidad} puntos de vitalidad."
                    )
                else:
                    print(
                        f"{self.nombre} no puede entrenar "
                        f"más vitalidad. Límite alcanzado."
                    )
            elif stat == "inteligencia":
                if self.inteligencia + cantidad <= self.inteligencia_max:
                    self.inteligencia += cantidad
                    self.puntos_entrenamiento -= cantidad
                    print(
                        f"{self.nombre} entrenó "
                        f"{cantidad} puntos de inteligencia."
                    )
                else:
                    print(
                        f"{self.nombre} no puede entrenar "
                        f"más inteligencia. Límite alcanzado."
                    )
        else:
            print(
                f"{self.nombre} no tiene suficientes "
                f"puntos de entrenamiento."
            )

    def mostrar_personaje(self):
        print(f"\n{self.nombre}\n")
        print(f"Vida: {self.vida}")
        print(f"Fuerza: {self.fuerza_total()}")
        print(f"Habilidad: {self.habilidad_total()}")
        print(f"Agilidad: {self.agilidad_total()}")
        print(f"Carisma: {self.carisma_total()}")
        print(f"Vitalidad: {self.vitalidad_total()}")
        print(f"Inteligencia: {self.inteligencia_total()}")