# Importamos la libreria
import pyfiglet
# Creamos una variable titulo que almacene lo que vamos a mostrar en pantalla 
Titulo = pyfiglet.figlet_format("Hector")
from colorama import init, Fore, Back, Style
init()
print(Fore.LIGHTMAGENTA_EX + Titulo + Style.RESET_ALL)
print(Fore.LIGHTWHITE_EX)

# Se crea una clase llamada CuentaBancaria
# Esta clase servirá como plantilla para crear objetos
# que representen cuentas bancarias 
class CuentaBancaria:

    # Constructor de la clase. 
    # Se ejecuta automáticamente cuando se crea un objeto 
    # saldo es un dato que recibirá el objeto. 
    def __init__(self, Saldo):

        # Se crea un atributo privado llamado _saldo 
        # Los dos guiones bajos indican encapsulamiento 
        # El saldo queda protegido dentro del objeto 
        self.__Saldo = Saldo

    # Se crea un metodo llamado mostrar_saldo 
    # Este metodo permitira visualizar el saldo almacenado. 
    def Mostrar_Saldo(self):

        # Muestra el valor del atributo privado 
        print(self.__Saldo)