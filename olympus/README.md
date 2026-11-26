Olympus - Estado actual del proyecto
Descripción

Olympus es un RPG de navegador inspirado en Gladiatus.

Actualmente el proyecto implementa:

- Personajes
- Equipamiento
- Sistema de estadísticas
- Poder total
- Sistema de experiencia
- Sistema de niveles
- Sistema de oro
- Enemigos
- Combate por rondas

Estructura del proyecto

olympus/

├── personajes/
│   └── personaje.py
│
├── enemigos/
│   └── enemigo.py
│
├── items/
│   └── equipamiento.py
│
├── combate/
│   └── combate.py
│
├── datos/
│   └── crear_items.py
│
└── main.py

Clase Personaje

- Crear personaje
    Personaje(nombre)
    Ejemplo:
    hercules = Personaje("Hércules")

- Equipar objeto
    equipar(item, slot)
    Ejemplo:
        hercules.equipar(
        espada_hierro,
        "arma"
        )
    Slots disponibles:
        arma
        casco
        armadura
        guantes
        botas
        anillo1
        anillo2
        amuleto

Calcular estadísticas
    fuerza_total(), habilidad_total(), etc
Devuelve:
    fuerza base + equipamiento, habilidad base + equipamiento, etc

Poder total
    poder_total()
Calcula:
    (
    fuerza +
    habilidad +
    agilidad +
    carisma +
    vitalidad +
    inteligencia
    ) / 6
    +
    (nivel * 10)
Utiliza las estadísticas totales incluyendo equipamiento.

Ganar experiencia
    ganar_experiencia(cantidad)
Ejemplo:
    hercules.ganar_experiencia(25)
Acciones:
    - suma experiencia
    - muestra mensaje
    - llama automáticamente a subir_nivel()

Subir nivel
    subir_nivel()
Condición:
    experiencia >= experiencia_necesaria
Acciones:
    - aumenta nivel
    - descuenta experiencia usada
    - aumenta máximos de estadísticas
    - recalcula vida

Ganar oro
    ganar_oro(cantidad)
Ejemplo:
    hercules.ganar_oro(100)
Acción:
    oro += cantidad

Mostrar personaje
    mostrar_personaje()
Muestra:
    Nombre
    Vida
    Nivel
    Oro
    Experiencia
    Fuerza
    Habilidad
    Agilidad
    Carisma
    Vitalidad
    Inteligencia
    Poder total

Clase Equipamiento

Crear equipamiento
    Equipamiento(
    nombre,
    fuerza,
    habilidad,
    agilidad,
    vitalidad,
    inteligencia,
    carisma
    )
Ejemplo:
    espada = Equipamiento(
        "Espada de Hierro",
        5,
        0,
        0,
        0,
        0,
        0
    )

Clase Enemigo

Crear enemigo
    Enemigo(
        nombre,
        nivel,
        vida,
        fuerza,
        experiencia,
        oro
    )
Ejemplo:
    lobo = Enemigo(
        "Lobo",
        1,
        50,
        5,
        10,
        15
    )

Combate

Iniciar combate
    combatir(personaje, enemigo)
Ejemplo:
    combatir(
        hercules,
        lobo
    )
Actualmente:
    - combate por rondas
    - personaje ataca
    - enemigo ataca
    - se muestran daños
    - se muestran vidas restantes

Victoria
Si el enemigo es derrotado:
    personaje.ganar_experiencia(
        enemigo.experiencia
    )
    personaje.ganar_oro(
        enemigo.oro
    )


API actual del proyecto

Crear personaje:
    hercules = Personaje("Hercules")

Crear enemigo:
    lobo = Enemigo(
        "Lobo",
        1,
        50,
        5,
        10,
        15
    )
Parametros:
    nombre
    nivel
    vida
    fuerza
    experiencia
    oro

Crear equipamientos:
    espada = Equipamiento(
        "Espada de Hierro",
        5,
        0,
        0,
        0,
        0,
        0
    )

Equipar objeto:
    hercules.equipar(
        espada,
        "arma"
    )
Slots disponibles:
    arma
    casco
    armadura
    guantes
    botas
    anillo1
    anillo2
    amuleto

Mostrar personaje:
    hercules.mostrar_personaje()
Muestra:
    nombre
    vida
    nivel
    oro
    experiencia
    estadísticas

Obtener fuerza total:
    hercules.fuerza_total()
Devuelve la fuerza base + equipamiento
Obtener habilidad total, agilidad total, etc etc, 
    hercules.estadistica_total() -> reemplazar estadistica por la que quiera calcular

Ganar experiencia:
    hercules.ganar_experiencia(50)
Agrega experiencia y verifica automaticamente si sube de nivel

Subir nivel:
    hercules.subir_nivel()
No hace falta llamarla manualmente porque la invoca ganar_experiencia()

Ganar oro:
    hercules.ganar_oro(100)
Agrega oro al personaje

Iniciar combate:
    combatir(
        hercules,
        lobo
    )
Inicia un combate por rondas entre un personaje y un enemigo.
Otorga recompensas si el enemigo es derrotado.


Próximas mecánicas

Pendientes para implementar:
    - doble golpe
    - crítico
    - esquiva
    - bloqueo
    - daño según arma
    - tipos de enemigo
    - inventario
    - tienda
    - compra de objetos
    - venta de objetos
    - arena de combate
    - misiones
    - entrenamiento de atributos
    - consumo de pociones
    - clanes


Historial de versiones

Version 0.1

Implementado:
    - Clase Personaje
    - Clase Equipamiento
    - Clase Enemigo
    - Sistema de equipamiento
    - Estadisticas Base
    - Estadisticas totales con equipamiento
    - Poder Total
    - Sistema de experiencia
    - Sistema de niveles
    - Sistema de oro
    - Combate por rondas
    - Recompensas al derrotar enemigos
    - Organizacion del proyecto en multiples archivos

