# Importamos la libreria
import pyfiglet
# Creamos una variable titulo que almacene lo que vamos a mostrar en pantalla 
Titulo = pyfiglet.figlet_format("Hector")
from colorama import init, Fore, Back, Style
init()
print(Fore.LIGHTMAGENTA_EX + Titulo + Style.RESET_ALL)
print(Fore.LIGHTWHITE_EX)

class Estudiante(): 
    def __init__ (self, nombre, nota):
        self.nombre = nombre
        self.nota = nota

    def imprimir(self): 
        print(f"Nombre: {self.nombre} \nNota: {self.nota}")

    def resultados(self): 
        if self.nota >= 60:
            print("🏅¡Has APROBADO!")
        else:
            print("❌¡Has REPROBADO!")

# Crear primer objeto Estudiante
estudiante1 = Estudiante(nombre = "Hector", nota = 80)
estudiante1.imprimir()
estudiante1.resultados()