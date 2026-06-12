# Importamos la libreria 
import pyfiglet
# Creamos una variable titulo que almacene lo que vamos a mostrar en pantalla 
Titulo = pyfiglet.figlet_format("Hector")
from colorama import init, Fore, Back, Style
init()
print(Fore.LIGHTMAGENTA_EX + Titulo + Style.RESET_ALL)
print(Fore.LIGHTWHITE_EX)

# Clase base Marino 
class Marino():
    def Hablar(self):
        print("🌊  Hola soy un animal marino!")

# Creamos clase Pulpo 
class Pulpo(Marino):
    # Creamos metodo hablar para Pulpo 
    def Hablar(self):
        print("🐙  Hola soy un pulpo!")

# Creamos clase ballena
class ballena(Marino):
    # Creamos metodo hablar para ballena 
    def Hablar(self, Mensaje):
        self.Mensaje = Mensaje
        print(Mensaje)

# Imprimimos en pantalla cada clase 
Marino = Marino()
Marino.Hablar()

Pulpo = Pulpo()
Pulpo.Hablar()

ballena = ballena()
ballena.Hablar("🐳  Hola soy una ballena!")