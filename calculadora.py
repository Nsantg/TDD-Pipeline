class Calculadora:
    def sumar(self, a, b):
        self._validar(a, b)
        return a + b

    def restar(self, a, b):
        self._validar(a, b)
        return a - b

    def multiplicar(self, a, b):
        self._validar(a, b)
        return a * b

    def dividir(self, a, b):
        self._validar(a, b)
        if b == 0:
            raise ValueError("No se puede dividir entre cero")
        return a / b

    def _validar(self, a, b):
        if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
            raise TypeError("Los operandos deben ser números")


# Compatibilidad con los tests actuales (funciones libres → delegan a la clase)
_calc = Calculadora()
sumar = _calc.sumar
restar = _calc.restar
multiplicar = _calc.multiplicar
dividir = _calc.dividir
