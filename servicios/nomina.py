class ServicioNomina:
    @staticmethod
    def procesar_pago(empleado):
        """El método 'calcular_pago' funcionará según la instancia."""
        
        pago = empleado.calcular_pago()
        print(f"Procesando pago para {empleado.nombre}...")
        print(f"Total a depositar: ${pago}")
        print("-" * 30)