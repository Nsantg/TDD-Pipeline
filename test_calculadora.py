import pytest
from calculadora import sumar, restar, multiplicar, dividir


def test_suma_positivos():
    assert sumar(2, 3) == 5


def test_resta_positivos():
    assert restar(5, 3) == 2


def test_multiplicar_positivos():
    assert multiplicar(3, 4) == 12


def test_dividir_positivos():
    assert dividir(10, 2) == 5


def test_dividir_por_cero_lanza_error():
    with pytest.raises(ValueError):
        dividir(10, 0)


# --- Validación de tipos ---
def test_sumar_con_texto_lanza_error():
    with pytest.raises(TypeError):
        sumar("a", 3)


def test_restar_con_texto_lanza_error():
    with pytest.raises(TypeError):
        restar(5, "b")


def test_multiplicar_con_texto_lanza_error():
    with pytest.raises(TypeError):
        multiplicar("x", 2)


def test_dividir_con_texto_lanza_error():
    with pytest.raises(TypeError):
        dividir(10, "z")
