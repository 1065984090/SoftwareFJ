from clases.excepciones import ErrorReserva


class Reserva:

    def __init__(self, cliente, servicio, duracion):

        if duracion <= 0:
            raise ErrorReserva("La duración debe ser mayor que cero")

        self.cliente = cliente
        self.servicio = servicio
        self.duracion = duracion
        self.estado = "Pendiente"

    def confirmar(self):
        self.estado = "Confirmada"

    def cancelar(self):
        self.estado = "Cancelada"

    def procesar(self):

        if self.estado == "Cancelada":
            raise ErrorReserva("No se puede procesar una reserva cancelada")

        return "Reserva procesada correctamente"

    def mostrar_reserva(self):

        return (
            f"Cliente: {self.cliente.nombre} | "
            f"Servicio: {self.servicio.nombre} | "
            f"Estado: {self.estado}"
        )