from clases.excepciones import ErrorCliente


class Cliente:

    def __init__(self, nombre, correo, telefono):

        if nombre.strip() == "":
            raise ErrorCliente("El nombre del cliente está vacío")

        if "@" not in correo:
            raise ErrorCliente("Correo inválido")

        if telefono.strip() == "":
            raise ErrorCliente("Teléfono inválido")

        self.nombre = nombre
        self.correo = correo
        self.telefono = telefono

    def mostrar_info(self):
        return f"{self.nombre} - {self.correo}"