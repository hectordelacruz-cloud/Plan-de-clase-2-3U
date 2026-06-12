# Importamos la libreria
import pyfiglet
# Creamos una variable titulo que almacene lo que vamos a mostrar en pantalla 
Titulo = pyfiglet.figlet_format("Hector")
from colorama import init, Fore, Back, Style
init()
print(Fore.LIGHTMAGENTA_EX + Titulo + Style.RESET_ALL)
print(Fore.LIGHTWHITE_EX)

# Se crea una clase llamada Persona.
# La clase sirve como plantilla para crear objetos.
class Persona:

    # Se define un método llamado saludar.
    # self representa al objeto que ejecuta el método. -
    # nombre es un parámetro que recibirá información cuando el método sea llamado 
    def Saludar(self, Nombre):

        # Se muestra un mensaje en pantalla.
        # La f antes de las comillas indica una f-string. 
        # Permite insertar el valor de la variable nombre dentro del texto. 
        print(f"Hola, {Nombre}")

# Se crea un objeto llamado p a partir de la clase Persona. 
p = Persona()

# El objeto p ejecuta el método saludar().
# Se envía el valor "Hector" como argumento al parámetro nombre.
p. Saludar("Hector")