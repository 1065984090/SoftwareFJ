from clases.servicio import Servicio


class Asesoria(Servicio):

    def __init__(self, nombre, precio, especialista):

        super().__init__(nombre, precio)

        self.especialista = especialista

    def calcular_costo(self):
        return self.precio * 0.9

    def descripcion(self):
        return f"Asesoría realizada por {self.especialista}"