class Empleado:
    def __init__(self, nombre, salario_base):
        self.nombre = nombre
        # ENCAPSULAMIENTO
        self.__salario_base = salario_base 

    # acceder al atributo
    def get_salario_base(self):
        return self.__salario_base

    # Metodo que será sobrescrito
    def calcular_pago(self):
        return self.__salario_base

    def __str__(self):
        return f"Empleado: {self.nombre}"