# Importamos la libreria
import pyfiglet
# Creamos una variable titulo que almacene lo que vamos a mostrar en pantalla 
Titulo = pyfiglet.figlet_format("Hector")
from colorama import init, Fore, Back, Style
init()
print(Fore.LIGHTMAGENTA_EX + Titulo + Style.RESET_ALL)
print(Fore.LIGHTWHITE_EX)

# Se crea una clase 
# NombreClase debe reemplazarse por el nombre que deseamos dar a la clase 
class NombreClase:
    # Se define el metodo constructor 
    # __init__ se ejecuta automaticamente al crear un objeto 
    # self representa al objeto actual 
    # Atributo1 y Atributo2 son parametros que recibirá el constructor 
    def __init__(self, Atributo1, Atributo2):

        # Se crea el Atributo1 dentro del objeto 
        # Se almacena el valor recibido en el parametro Atributo1
        self.Atributo1 = Atributo1

        # Se crea el Atributo2 dentro del objeto 
        # Se almacena el valor recibido en el parametro Atributo2 
        self.Atributo2 = Atributo2