# Importamos la libreria
import pyfiglet
# Creamos una variable titulo que almacene lo que vamos a mostrar en pantalla 
Titulo = pyfiglet.figlet_format("Hector")
from colorama import init, Fore, Back, Style
init()
print(Fore.LIGHTMAGENTA_EX + Titulo + Style.RESET_ALL)
print(Fore.LIGHTWHITE_EX)

# Se crea una clase llamada Perro.
# La clase es una plantilla para crear objetos de tipo Perro. 
class Perro:

    # Se define un método llamado ladra. 
    # Un método es una función que pertenece a una clase. 
    # self representa al objeto que ejecutará el método. 
    def Ladra(self):

        # Muestra en pantalla el sonido que hace el perro. 
        print("¡Guau!")

# Se crea un objeto llamado Mi_Perro 
# a partir de la clase Perro.
Mi_Perro = Perro()

# El objeto mi_perro ejecuta el método ladra(). 
# Al ejecutarse, se mostrará el mensaje "Guau".
Mi_Perro.Ladra()