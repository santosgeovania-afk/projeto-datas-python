from datetime import date, timedelta
from calculos import calcular_idade, dias_ate_data, dias_desde_data


def test_calcular_idade():
    nascimento = date(2000, 1, 1)

    idade = calcular_idade(nascimento)

    assert idade >= 26


def test_dias_ate_data():
    data_futura = date.today() + timedelta(days=10)

    resultado = dias_ate_data(data_futura)

    assert resultado == 10


def test_dias_desde_data():
    data_passada = date.today() - timedelta(days=20)

    resultado = dias_desde_data(data_passada)

    assert resultado == 20