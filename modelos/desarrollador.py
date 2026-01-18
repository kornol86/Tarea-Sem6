from .empleado import Empleado

# HERENCIA
class Desarrollador(Empleado):
    def __init__(self, nombre, salario_base, lenguaje, bono_proyecto):
        super().__init__(nombre, salario_base)
        self.lenguaje = lenguaje
        self.bono_proyecto = bono_proyecto

    # Sobrescribimos el método calcular_pago
    def calcular_pago(self):
        # Accedemos al salario base
        return self.get_salario_base() + self.bono_proyecto

    def __str__(self):
        return f"Desarrollador: {self.nombre} (Lenguaje: {self.lenguaje})"