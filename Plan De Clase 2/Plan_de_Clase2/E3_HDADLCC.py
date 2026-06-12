# Importamos la libreria
import pyfiglet
# Creamos una variable titulo que almacene lo que vamos a mostrar en pantalla 
Titulo = pyfiglet.figlet_format("Hector")
from colorama import init, Fore, Back, Style
init()
print(Fore.LIGHTMAGENTA_EX + Titulo + Style.RESET_ALL)
print(Fore.LIGHTWHITE_EX)

# La clase es una plantilla para crear objetos de tipo Perro 
class Perro:

    # Se define el constructor de la clase 
    # Este metodo se ejecuta automaticamente cuando se crea un objeto 
    # self representa el objeto actual 
    # nombre recibe el nombre del perro 
    # raza recibe la raza del perro 
    def __init__(self, Nombre, Raza):
        # Se crea el atributo nombre dentro del objeto 
        # self.nombre pertenece al objeto 
        # Se almacena el valor recibido en el parametro nombre 
        self.Nombre = Nombre

        # Se crea el atributo raza dentro del objeto 
        # self.Raza pertenece al objeto 
        # Se almacena el valor recibido en el parametro raza 
        self.Raza = Raza