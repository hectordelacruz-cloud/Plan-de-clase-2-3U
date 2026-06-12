# Importamos la libreria
import pyfiglet
# Creamos una variable titulo que almacene lo que vamos a mostrar en pantalla 
Titulo = pyfiglet.figlet_format("Hector")
from colorama import init, Fore, Back, Style
init()
print(Fore.LIGHTMAGENTA_EX + Titulo + Style.RESET_ALL)
print(Fore.LIGHTWHITE_EX)

# Crear clase llamada Perro 
class Perro:
    # pass indica que la clase está vacía
    # y que por el momento no tiene atributos
    # ni metodos definidos para mostrar
    pass