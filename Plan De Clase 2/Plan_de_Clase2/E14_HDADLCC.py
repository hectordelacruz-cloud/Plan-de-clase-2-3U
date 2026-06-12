# Importamos la libreria
import pyfiglet
# Creamos una variable titulo que almacene lo que vamos a mostrar en pantalla 
Titulo = pyfiglet.figlet_format("Hector")
from colorama import init, Fore, Back, Style
init()
print(Fore.LIGHTMAGENTA_EX + Titulo + Style.RESET_ALL)
print(Fore.LIGHTWHITE_EX)

# Se crea una clase llamada CuentaBancaria
class CuentaBancaria:

    # Constructor de la clase 
    def __init__(self, Saldo):

        # Atributo privado 
        # El usuario no debe modificarlo directamente 
        self.__Saldo = Saldo

    # Metodo público para depositar dinero 
    def Depositar(self, Cantidad):

        # Proceso interno oculto al usuario 
        self.__Saldo += Cantidad

        print("Depósito realizado correctamente")

    # Metodo público para consultar saldo 
    def Consultar_Saldo(self):

        # Devuelve el saldo actual 
        return self.__Saldo

# Crear objeto 
Cuenta = CuentaBancaria(1000)

# Depositar dinero 
Cuenta.Depositar(500)

# Consultar saldo 
print("Saldo actual:", Cuenta.Consultar_Saldo())