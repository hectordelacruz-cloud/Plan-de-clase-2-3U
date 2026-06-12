# Importamos la libreria
import pyfiglet
# Creamos una variable titulo que almacene lo que vamos a mostrar en pantalla 
Titulo = pyfiglet.figlet_format("Hector")
from colorama import init, Fore, Back, Style
init()
print(Fore.LIGHTMAGENTA_EX + Titulo + Style.RESET_ALL)
print(Fore.LIGHTWHITE_EX)

# La clase es una plantilla para crear objetos
class Perro:

    # Se crea un metodo llamado ladrar 
    # Un metodo es una funcion que esta dentro de una clase 
    # self representa al objeto que ejecutará el metodo 
    def Ladrar(self):

        # Esta instruccion muestra un mensaje en pantalla 
        # En este caso, representa el sonido que hace el perro 
        print("¡Guau!")