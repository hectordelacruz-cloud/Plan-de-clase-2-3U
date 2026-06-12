# Importamos la libreria
import pyfiglet
# Creamos una variable titulo que almacene lo que vamos a mostrar en pantalla 
Titulo = pyfiglet.figlet_format("Hector")
from colorama import init, Fore, Back, Style
init()
print(Fore.LIGHTMAGENTA_EX + Titulo + Style.RESET_ALL)
print(Fore.LIGHTWHITE_EX)

# Clase base Fabrica
class Fabrica():
    def __init__(self, Llantas, Color, Precio):
        self._Llantas = Llantas
        self._Color = Color
        self._Precio = Precio

# Creamos clase Moto 
class Moto(Fabrica):
    def Cantidad(self):
        print("🏍  La cantidad de llantas: {}\nEl color es: {}\nEl precio es: {}".format(
            self._Llantas, self._Color, self._Precio))

# Creamos clase Carro
class Carro(Fabrica):
    def Cantidad(self):
        print("🏎  La cantidad de llantas: {}\nEl color es: {}\nEl precio es: {}".format(
            self._Llantas, self._Color, self._Precio))

# Crear objeto tipo Moto con todos sus atributos 
print("Objeto = Moto")
Moto = Moto(Llantas=2, Color="Negro", Precio="Q.200")
Moto.Cantidad()

# Crear objeto tipo Carro con todos sus atributos
print("Objeto = Carro")
Carro = Carro(Llantas=4, Color="Azul", Precio="Q.600")
Carro.Cantidad()