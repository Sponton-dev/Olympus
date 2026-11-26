class Personaje:
    def __init__(self, nombre):
        self.nombre = nombre
        self.vida = 100
        self.fuerza = 10
        self.habilidad = 10
        self.agilidad = 10
        self.vitalidad = 10
        self.carisma = 10
        self.inteligencia = 10

    def atacar(self, enemigo, arma):
        puntos = 0
        danio = arma.danio
        if enemigo.vida == 0:
            print(f"{enemigo.nombre} ya ha sido derrotado. No se puede atacar nuevamente.")
            return
        if self.fuerza > enemigo.fuerza:
            danio = arma.danio + (self.fuerza - enemigo.fuerza)
            puntos += 1
        if self.habilidad > enemigo.habilidad:
            danio = arma.danio + (self.habilidad - enemigo.habilidad)
            puntos += 1
        if self.agilidad > enemigo.agilidad:
            danio = arma.danio + (self.agilidad - enemigo.agilidad)
            puntos += 1
        if self.vitalidad > enemigo.vitalidad:
            danio = arma.danio + (self.vitalidad - enemigo.vitalidad)
            puntos += 1
        if self.carisma > enemigo.carisma:
            danio = arma.danio + (self.carisma - enemigo.carisma)
            puntos += 1
        if self.inteligencia > enemigo.inteligencia:
            danio = arma.danio + (self.inteligencia - enemigo.inteligencia)
            puntos += 1
        
        if puntos >= 4:
            enemigo.vida -= danio
            print(f"{self.nombre} ha golpeado a {enemigo.nombre} con éxito!")
        elif 1 <= puntos < 4:
            enemigo.vida -= danio // 2
            print(f"{self.nombre} ha golpeado a {enemigo.nombre} parcialmente.")
        else:
            print(f"{self.nombre} ha fallado el ataque a {enemigo.nombre}.")
        
        if enemigo.vida < 0:
            enemigo.vida = 0
            print(f"{enemigo.nombre} ha sido derrotado por {self.nombre}.")
        else:
            print(f"Vida restante de {enemigo.nombre}: {enemigo.vida}")

class Arma:
    def __init__(self, nombre, danio):
        self.nombre = nombre
        self.danio = danio

espada = Arma("Espada", 9)
lanza = Arma("Lanza", 8)

hercules = Personaje("Hércules")
leon = Personaje("León")

def asignar_estadisticas(personaje, fuerza, habilidad, agilidad, vitalidad, carisma, inteligencia):
    personaje.fuerza = fuerza
    personaje.habilidad = habilidad
    personaje.agilidad = agilidad
    personaje.vitalidad = vitalidad
    personaje.carisma = carisma
    personaje.inteligencia = inteligencia

def asignar_estadisticas_armas(arma, danio):
    arma.danio = danio

asignar_estadisticas(hercules, 12, 10, 11, 10, 9, 8)
asignar_estadisticas_armas(espada, 12)

hercules.atacar(leon, espada)
