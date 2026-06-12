# Importamos la libreria
import pyfiglet
# Creamos una variable titulo que almacene lo que vamos a mostrar en pantalla 
Titulo = pyfiglet.figlet_format("Hector")
from colorama import init, Fore, Back, Style
init()
print(Fore.LIGHTMAGENTA_EX + Titulo + Style.RESET_ALL)
print(Fore.LIGHTWHITE_EX)

# Se crea una clase llamada Animal 
# Esta será la clase padre o superclase 
class Animal:

    # Se define un metodo llamado sonido  
    # Este metodo devuelve un sonido genérico 
    def Sonido(self):

        # Retorna el texto "Sonido generico".
        return "Sonido generico"

# Se crea una clase llamada Perro 
# Entre paréntesis se indica que Perro hereda de Animal 
# Perro se convierte en la clase hija o subclase
class Perro(Animal):

    # Se crea nuevamente el metodo sonido 
    # Este metodo reemplaza al metodo sonido heredado de Animal 
    def Sonido(self):

        # Retorna el sonido especifico del perro 
        return "¡¡Guau!!"

# Se crea un objeto llamado mi_perro 
# utilizando la clase Perro 
Mi_Perro = Perro()

# Se ejecuta el metodo sonido() del objeto. 
# Como Perro tiene su propio metodo sonido(), 
# se ejecuta el de la clase Perro y no el de Animal. 
print(Mi_Perro.Sonido())