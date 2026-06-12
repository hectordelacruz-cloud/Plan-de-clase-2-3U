# Importamos la libreria
import pyfiglet
# Creamos una variable titulo que almacene lo que vamos a mostrar en pantalla 
Titulo = pyfiglet.figlet_format("Hector")
from colorama import init, Fore, Back, Style
init()
print(Fore.LIGHTMAGENTA_EX + Titulo + Style.RESET_ALL)
print(Fore.LIGHTWHITE_EX)

# Clase Alumno 
class Alumno:

    # Constructor 
    def __init__(self, Nombre, Nota1, Nota2):

        self.Nombre = Nombre
        self.Nota1 = Nota1
        self.Nota2 = Nota2

    # Metodo para calcular promedio 
    def Mostrar_Promedio(self):

        Promedio = (self.Nota1 + self.Nota2) / 2

        return Promedio

# Crear objeto 
Alumno1 = Alumno("Carlos", 80, 90)

# Mostrar promedio 
print("Promedio:", Alumno1.Mostrar_Promedio())