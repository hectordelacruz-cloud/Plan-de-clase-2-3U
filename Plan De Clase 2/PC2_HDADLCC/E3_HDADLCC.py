# Importamos la libreria
import pyfiglet
# Creamos una variable titulo que almacene lo que vamos a mostrar en pantalla 
Titulo = pyfiglet.figlet_format("Hector")
from colorama import init, Fore, Back, Style
init()
print(Fore.LIGHTMAGENTA_EX + Titulo + Style.RESET_ALL)
print(Fore.LIGHTWHITE_EX)

# Definición de la clase Persona
class Persona:
    def __init__(self, n, e):
        self.Nombre = n # Asigna el nombre recibido 
        self.Edad = e # Asigna la edad recibida 

    def Cumpleaños(self):
        self.Edad += 1 # Incrementa la edad en 1 

P = Persona(input("😊 Ingrese el nombre: "), int(input("🔢 Ingrese la edad: ")))

# Llama dos veces al metodo cumpleaños para sumar 2 años
P.Cumpleaños()
P.Cumpleaños()

# Muestra el resultado con un mensaje bien formado 
print(f"😁 {P.Nombre} cumple {P.Edad} años")