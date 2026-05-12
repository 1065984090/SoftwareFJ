from clases.cliente import Cliente
from clases.reserva import Reserva
from clases.excepciones import ErrorCliente, ErrorReserva, ErrorServicio

from servicios.sala import ReservaSala
from servicios.equipo import AlquilerEquipo
from servicios.asesoria import Asesoria


print("\n--- SISTEMA SOFTWARE FJ ---\n")


# CLIENTE VÁLIDO

try:

    cliente1 = Cliente("Angie", "angie@gmail.com", "300123")

    print(cliente1.mostrar_info())

except ErrorCliente as e:

    print("Error cliente:", e)

    with open("logs.txt", "a") as archivo:
        archivo.write(str(e) + "\n")


# CLIENTE INVÁLIDO

try:

    cliente2 = Cliente("", "correo_malo", "")

except ErrorCliente as e:

    print("Error cliente:", e)

    with open("logs.txt", "a") as archivo:
        archivo.write(str(e) + "\n")


# SERVICIO VÁLIDO

try:

    sala1 = ReservaSala("Sala VIP", 500000, 20)

    print(sala1.descripcion())

    print("Costo:", sala1.calcular_costo())

except ErrorServicio as e:

    print("Error servicio:", e)

    with open("logs.txt", "a") as archivo:
        archivo.write(str(e) + "\n")


# RESERVA VÁLIDA

try:

    reserva1 = Reserva(cliente1, sala1, 3)

    reserva1.confirmar()

    print(reserva1.mostrar_reserva())

    print(reserva1.procesar())

except ErrorReserva as e:

    print("Error reserva:", e)

    with open("logs.txt", "a") as archivo:
        archivo.write(str(e) + "\n")

# RESERVA INVÁLIDA

try:

    reserva2 = Reserva(cliente1, sala1, -5)

except ErrorReserva as e:

    print("Error reserva:", e)

    with open("logs.txt", "a") as archivo:
        archivo.write(str(e) + "\n")

else:

    print("Reserva creada correctamente")

finally:

    print("Proceso de reserva finalizado")
    
    # CANCELAR RESERVA

try:

    reserva3 = Reserva(cliente1, sala1, 2)

    reserva3.cancelar()

    print(reserva3.mostrar_reserva())

    print(reserva3.procesar())

except ErrorReserva as e:

    print("Error reserva:", e)

    with open("logs.txt", "a") as archivo:
        archivo.write(str(e) + "\n")