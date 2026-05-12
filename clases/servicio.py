from abc import ABC, abstractmethod
from clases.excepciones import ErrorServicio


class Servicio(ABC):

    def __init__(self, nombre, precio):

        if nombre.strip() == "":
            raise ErrorServicio("El servicio debe tener nombre")

        if precio <= 0:
            raise ErrorServicio("El precio debe ser mayor que cero")

        self.nombre = nombre
        self.precio = precio

    @abstractmethod
    def calcular_costo(self):
        pass

    @abstractmethod
    def descripcion(self):
        pass