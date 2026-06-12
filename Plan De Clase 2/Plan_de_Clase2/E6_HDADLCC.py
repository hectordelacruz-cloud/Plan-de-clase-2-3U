# Importamos la libreria
import pyfiglet
# Creamos una variable titulo que almacene lo que vamos a mostrar en pantalla 
Titulo = pyfiglet.figlet_format("Hector")
from colorama import init, Fore, Back, Style
init()
print(Fore.LIGHTMAGENTA_EX + Titulo + Style.RESET_ALL)
print(Fore.LIGHTWHITE_EX)

# Se crea una clase llamada Persona
# La clase sirve como plantilla para crear objetos de tipo persona 
class Persona:

    # Se define el metodo constructor 
    # Este metodo se ejecuta automaticamente al crear un objeto 
    # self representa al objeto actual
    # nombre y edad son datos que recibirá el objeto 
    def __init__(self, Nombre, Edad):

        # Se crea el atributo nombre dentro del objeto 
        # Se almacena el valor recibido en el parametro nombre 
        self.Nombre = Nombre

        # Se crea el atributo edad dentro del objeto 
        # Se almacena el valor recibido en el parametro edad 
        self.Edad = Edad

# Se crea un objeto llamado personal utilizando la clase Persona
# Se envian dos datos al constructor: 
# nombre = "Hector" 
# edad = 17 
Persona1 = Persona("Hector", 17)

# Se imprime el valor almacenado en el atributo nombre 
# del objeto persona1 
# El resultado que aparecerá en pantalla será: "Hector" 
print(Persona1.Nombre)