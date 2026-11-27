class Personaje:

    def __init__(self, nombre):

        self.nombre = nombre
        self.vida = 100
        self.nivel = 1
        self.experiencia = 0
        self.experiencia_necesaria = 100
        self.oro = 100
        self.puntos_entrenamiento = 0
        
        self.stats = {
            "fuerza": 10,
            "habilidad": 10,
            "agilidad": 10,
            "carisma": 10,
            "vitalidad": 10,
            "inteligencia": 10,
        }
        self.daño_base = 8
        self.stats_max = {
            "fuerza": 100,
            "habilidad": 100,
            "agilidad": 100,
            "carisma": 100,
            "vitalidad": 100,
            "inteligencia": 100
        }
        
        self.costos_entrenamiento = {
            "fuerza": 100,
            "habilidad": 100,
            "agilidad": 100,
            "carisma": 100,
            "vitalidad": 100,
            "inteligencia": 100
        }

        self.equipamiento = {
            "arma": None,
            "casco": None,
            "pechera": None,
            "escudo": None,
            "munequeras": None,
            "pantalones": None,
            "botas": None,
            "anillo1": None,
            "anillo2": None,
            "amuleto": None
        }
    
    def poder_total(self):
        suma = 0
        for stat in self.stats:
            suma += self.stat_total(stat)
        return (
            suma / len(self.stats)
            + self.nivel * 10
        )
    
    def daño_total(self):
        total = self.daño_base
        for item in self.equipamiento.values():
            if item:
                total += item.bonificaciones.get("daño", 0)
        return total

    def equipar(self, item):
        self.equipamiento[item.slot] = item
        print(
            f"{self.nombre} equipó {item.nombre} en el slot {item.slot}."
        )
    
    def stat_total(self, stat):
        total = self.stats[stat]
        for item in self.equipamiento.values():
            if item:
                total += item.bonificaciones.get(stat, 0)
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
            self.stats["fuerza"] += 1
            self.stats["habilidad"] += 1
            self.stats["agilidad"] += 1
            self.stats["carisma"] += 1
            self.stats["vitalidad"] += 1
            self.stats["inteligencia"] += 1
            # aumenta las stats maximas al subir de nivel
            self.stats_max["fuerza"] += 5
            self.stats_max["habilidad"] += 5
            self.stats_max["agilidad"] += 5
            self.stats_max["carisma"] += 5
            self.stats_max["vitalidad"] += 5
            self.stats_max["inteligencia"] += 5
            self.vida = 100 + (self.stat_total("vitalidad") * 2)
            self.puntos_entrenamiento += 4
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
    
    def aplicar_entrenamiento(self, stat):
        self.stats[stat] += 1
        self.stats_max[stat] += 1
        if self.stats[stat] % 5 == 0:
            self.stats_max[stat] += 2
            print(
                f"{self.nombre} alcanzó un hito en {stat}! Máximo +2 puntos extra."
            )
    
    def entrenar(self, stat):
        if stat not in self.stats:
            print("La estadística no existe.")
            return
        # Prioridad a los puntos de entrenamiento
        if self.puntos_entrenamiento > 0:
            self.puntos_entrenamiento -= 1
            self.aplicar_entrenamiento(stat)
            print(
                f"{self.nombre} entrenó {stat} usando un punto de entrenamiento."
            )
        else:
            costo = self.costos_entrenamiento[stat]
            if self.oro >= costo:
                self.oro -= costo
                self.aplicar_entrenamiento(stat)
                self.costos_entrenamiento[stat] = int(costo * 1.05)  # Aumenta el costo en un 5%
                print(
                    f"{self.nombre} entrenó {stat} gastando {costo} monedas de oro."
                )
            else:
                print(
                    f"{self.nombre} no tiene puntos de entrenamiento ni oro suficiente."
                )
    
    def mostrar_stats(self):
        print(f"\n=== {self.nombre} ===")
        print(f"Nivel: {self.nivel}")
        print(f"Oro: {self.oro}")
        print(
            f"Puntos entrenamiento: {self.puntos_entrenamiento}"
        )
        for stat in self.stats:
            print(
                f"{stat.capitalize()}: "
                f"{self.stats[stat]}"
                f" / "
                f"{self.stats_max[stat]}"
            )
    
    def mostrar_costos_entrenamiento(self):
        print("\nCostos de entrenamiento:")
        for stat, costo in self.costos_entrenamiento.items():
            print(
                f"{stat.capitalize()}: "
                f"{costo} de oro"
            )
    
    def mostrar_personaje(self):
        print(f"\n{self.nombre}\n")
        print(f"Vida: {self.vida}")
        print(f"Nivel: {self.nivel}")
        print(f"Daño: {self.daño_total()}")
        for stat in self.stats:
            print(
                f"{stat.capitalize()}: "
                f"{self.stat_total(stat)}"
            )
        print(f"Poder: {self.poder_total()}")
