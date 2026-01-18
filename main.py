from modelos.empleado import Empleado
from modelos.desarrollador import Desarrollador
from servicios.nomina import ServicioNomina

def ejecutar_sistema():
    # Creación de instancias
    emp_general = Empleado("Ana García", 1500)
    dev_senior = Desarrollador("Luis Torres", 2500, "Python", 500)

    print("--- Sistema de Recursos Humanos ---\n")

    # Demostración de funcionamiento y polimorfismo
    lista_empleados = [emp_general, dev_senior]

    for e in lista_empleados:
        print(e) # Llama al __str__ de cada clase
        ServicioNomina.procesar_pago(e)

if __name__ == "__main__":
    ejecutar_sistema()