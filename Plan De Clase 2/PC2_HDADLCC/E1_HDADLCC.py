# Importamos la libreria
import pyfiglet
# Creamos una variable titulo que almacene lo que vamos a mostrar en pantalla 
Titulo = pyfiglet.figlet_format("Hector")
from colorama import init, Fore, Back, Style
init()
print(Fore.LIGHTMAGENTA_EX + Titulo + Style.RESET_ALL)
print(Fore.LIGHTWHITE_EX)


# Se define la clase llamada Alumno 
class Alumno:
    # Metodo constructor que se ejecuta automaticamente al crar un nuevo objeto 
    def __init__(self, Nombre, Promedio):
        # Se crea un atributo llamado 'Nombre' y se le asigna el valor recibido por parametro 
        self.Nombre = Nombre
        # Se crea un atributo llamado 'Promedio' y se le asigna el valor recibido por parametro 
        self.Promedio = Promedio

    # Metodo para obtener el nombre del alumno 
    def Obtener_Nombre(self):
        return self.Nombre # Devuelve el nombre almacenado en el atributo 

    # Metodo para obtener el promedio del alummno  
    def Obtener_Promedio(self):
        return self.Promedio # Devuelve el promedio almacenado 

    # Metodo para modificar el promedio del alumno
    def Cambiar_Promedio(self, Nuevo_Promedio):
        self.Promedio = Nuevo_Promedio # Se actualiza el valor del atributo 'Promedio' 


# Se le solicita al usuario que ingrese el promedio del alumno
Nombre_Ingresado = input("🤵  Ingrese el Nombre del alumno: ")

# Se le solicita al usuario que ingrese el promedio del alumno
Promedio_Ingresado = float(input("📋  Ingrese el promedio del alumno: "))

# Se crea un objeto de la clase Alumno con los datos ingresados por el usuario
Alumno1 = Alumno(Nombre_Ingresado, Promedio_Ingresado)

# Se muestra el nombre del alumno usando el metodo Obtener_Nombre 
print("🤵  Nombre del alumno: ", Alumno1.Obtener_Nombre())

# Se muestra el promedio del alumno usando el metodo Obtener_Promedio 
print("📋  Promedio del alumno: ", Alumno1.Obtener_Promedio())

# Se le solicita un nuevo promedio al usuario para modificar el dato existene 
Nuevo_Promedio = float(input("🤵📋  Ingrese un nuevo promedio para el alumno: "))

# Se llama al metodo Cambiar_Promedio para actualizar el promedio del alumno 
Alumno1.Cambiar_Promedio(Nuevo_Promedio)

# Se muestra el nuevo promedio actualizado 
print("📋 Nuevo promedio actualizado: ", Alumno1.Obtener_Promedio())