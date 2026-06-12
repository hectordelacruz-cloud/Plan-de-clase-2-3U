# Importamos la libreria
import pyfiglet
# Creamos una variable titulo que almacene lo que vamos a mostrar en pantalla 
Titulo = pyfiglet.figlet_format("Hector")
from colorama import init, Fore, Back, Style
init()
print(Fore.LIGHTMAGENTA_EX + Titulo + Style.RESET_ALL)
print(Fore.LIGHTWHITE_EX)

# Se crea una clase llamada Carro
# La clase servirá como plantilla para crear objetos
class Carro:

    # Se crea un atributo de clase llamado ruedas
    # Este atributo pertenece a la clase Carro
    # Todos los objetos creados a partir de esta clase
    # compartirán este mismo valor
    Ruedas = 4

# Se muestra el valor del atributo de clase Ruedas
# No es necesario crear un objeto para acceder a el
# Se puede acceder directamente utilizando el nombre de la clase
print(Carro.Ruedas)