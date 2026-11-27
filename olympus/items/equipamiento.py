class Equipamiento:

    def __init__(
        self,
        nombre,
        slot,
        bonificaciones=None
    ):

        self.nombre = nombre
        self.slot = slot
        self.bonificaciones = (
            bonificaciones if bonificaciones else {}
        )