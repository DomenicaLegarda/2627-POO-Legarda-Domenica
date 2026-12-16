class Cliente:
    """Representa a una persona registrada en el restaurante."""

    def __init__(self, nombre, identificacion, telefono, mesa):
        self.nombre = nombre
        self.identificacion = identificacion
        self.telefono = telefono
        self.mesa = mesa

    def __str__(self):
        return f"{self.nombre} | C.I.: {self.identificacion} | Teléfono: {self.telefono} | Mesa: {self.mesa}"
