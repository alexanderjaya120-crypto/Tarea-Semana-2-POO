"""
Tarea Semana 2 - Programación Orientada a Objetos
Clase que representa un objeto del mundo real: una cuenta bancaria.
"""


class CuentaBancaria:
    """Representa una cuenta bancaria sencilla."""

    def __init__(self, titular, numero_cuenta, saldo=0.0):
        # Atributos
        self.titular = titular
        self.numero_cuenta = numero_cuenta
        self.saldo = saldo

    # Métodos
    def depositar(self, monto):
        """Suma un monto al saldo si es válido."""
        if monto > 0:
            self.saldo += monto
            print(f"Depósito de ${monto:.2f} realizado. Saldo actual: ${self.saldo:.2f}")
        else:
            print("Error: el monto a depositar debe ser mayor que cero.")

    def retirar(self, monto):
        """Resta un monto del saldo si hay fondos suficientes."""
        if monto <= 0:
            print("Error: el monto a retirar debe ser mayor que cero.")
        elif monto > self.saldo:
            print(f"Fondos insuficientes. Saldo actual: ${self.saldo:.2f}")
        else:
            self.saldo -= monto
            print(f"Retiro de ${monto:.2f} realizado. Saldo actual: ${self.saldo:.2f}")

    def mostrar_informacion(self):
        """Muestra los datos de la cuenta."""
        print("-" * 40)
        print(f"Titular:        {self.titular}")
        print(f"N° de cuenta:   {self.numero_cuenta}")
        print(f"Saldo:          ${self.saldo:.2f}")
        print("-" * 40)


# Programa principal
if __name__ == "__main__":
    # Creación de dos objetos diferentes
    cuenta1 = CuentaBancaria("María Pérez", "0012345678", 500.00)
    cuenta2 = CuentaBancaria("Juan Torres", "0098765432")

    print("=== Estado inicial ===")
    cuenta1.mostrar_informacion()
    cuenta2.mostrar_informacion()

    print("\n=== Operaciones de María ===")
    cuenta1.depositar(250.50)
    cuenta1.retirar(100)
    cuenta1.retirar(1000)  # Fondos insuficientes

    print("\n=== Operaciones de Juan ===")
    cuenta2.depositar(300)
    cuenta2.retirar(50)
    cuenta2.depositar(-20)  # Monto inválido

    print("\n=== Estado final ===")
    cuenta1.mostrar_informacion()
    cuenta2.mostrar_informacion()
