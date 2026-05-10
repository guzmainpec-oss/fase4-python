# =========================================
# PROYECTO FASE 4
# MANEJO DE EXCEPCIONES EN PYTHON
# =========================================

# Clase Calculadora
class Calculadora:

    # Método para dividir números
    def dividir(self):

        try:
            # Solicitar primer número
            numero1 = int(input("Ingrese el primer número: "))

            # Solicitar segundo número
            numero2 = int(input("Ingrese el segundo número: "))

            # Realizar división
            resultado = numero1 / numero2

            # Mostrar resultado
            print("El resultado es:", resultado)

        # Error si divide entre cero
        except ZeroDivisionError:
            print("ERROR: No se puede dividir entre cero")

        # Error si escribe letras
        except ValueError:
            print("ERROR: Debe ingresar números válidos")

        # Mensaje final
        finally:
            print("Programa finalizado")


# Crear objeto
calc = Calculadora()

# Ejecutar método
calc.dividir()
