# Importamos la libreria
import pyfiglet
# Creamos una variable titulo que almacene lo que vamos a mostrar en pantalla 
Titulo = pyfiglet.figlet_format("Hector")
from colorama import init, Fore, Back, Style
init()
print(Fore.LIGHTMAGENTA_EX + Titulo + Style.RESET_ALL)
print(Fore.LIGHTWHITE_EX)

# Se crea una clase llamada Perro 
class Perro:

    # Metodo sonido 
    # Devuelve el sonido característico del perro 
    def Sonido(self):

        # Retorna la palabra Guau. 
        return "Guau"

# Se crea una clase llamada Gato.
class Gato:

    # Método sonido. 
    # Tiene el mismo nombre que el método de la clase Perro 
    def Sonido(self):

        # Retorna la palabra Miau 
        return "Miau"

# Se crea una lista llamada animales 
# Dentro de la lista se almacenan objetos de diferentes clases 
Animales = [Perro(), Gato()]

# Se recorre cada objeto almacenado en la lista 
for Animal in Animales:

    # Se ejecuta el metodo sonido() de cada objeto 
    # Dependiendo del objeto, el resultado será diferente
    print(Animal.Sonido())