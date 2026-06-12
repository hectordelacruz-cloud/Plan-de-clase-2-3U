# Importamos la libreria
import pyfiglet
# Creamos una variable titulo que almacene lo que vamos a mostrar en pantalla 
Titulo = pyfiglet.figlet_format("Hector")
from colorama import init, Fore, Back, Style
init()
print(Fore.LIGHTMAGENTA_EX + Titulo + Style.RESET_ALL)
print(Fore.LIGHTWHITE_EX)

class Calculadora(): 
    def __init__ (self, num1, num2):
        self._num1 = num1 # Almacena el primer numero
        self._num2 = num2 # Almacena el segundo numero

    def suma(self): 
        resultado = self._num1 + self._num2 # Suma los dos numeros
        print(f"➕  El resultado de La suma es: {self._num1} + {self._num2} = {resultado}")

    def resta(self): 
        resultado = self._num1 - self._num2 # Resta los dos nuneros
        print(f"➖  El resultado de la resta es: {self._num1} - {self._num2} = {resultado}")

    def division(self): 
        resultado = self._num1 // self._num2 # División entera
        print(f"❇   El resultado de la division es: {self._num1} / {self._num2} = {resultado}")

    def multiplicacion(self): 
        resultado = self._num1 * self._num2 # Multiplica Los dos numeros
        print(f"➗  El resultado de la multiplicacion es: {self._num1} * {self._num2} = {resultado}")

# Crear objetos y realizar operaciones
Operacion = Calculadora(num1=20, num2=5)
Operacion.suma()

Operacion = Calculadora(num1=20, num2=10)
Operacion.resta()

Operacion = Calculadora(num1=30, num2=3)
Operacion.division()

Operacion = Calculadora(num1=10, num2=4)
Operacion.multiplicacion()