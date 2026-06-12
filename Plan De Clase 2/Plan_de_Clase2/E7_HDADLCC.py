# Importamos la libreria
import pyfiglet
# Creamos una variable titulo que almacene lo que vamos a mostrar en pantalla 
Titulo = pyfiglet.figlet_format("Hector")
from colorama import init, Fore, Back, Style
init()
print(Fore.LIGHTMAGENTA_EX + Titulo + Style.RESET_ALL)
print(Fore.LIGHTWHITE_EX)

# Se crea una clase llamada Carro 
# La clase sirve como plantilla para crear objetos 
class Carro:

    # Se define el metodo constructor 
    # Este metodo se ejecuta automaticamente al crear un objeto 
    # self representa al objeto actual 
    # color es un dato que recibirá el objeto 
    def __init__(self, Color):

        # Se crea un atributo de instancia llamado color 
        # El atributo pertenece unicamente al objeto que se está creando 
        # Se almacena el valor recibido en el parámetro color 
        self.Color = Color