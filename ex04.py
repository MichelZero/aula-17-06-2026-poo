# autor: michel
# data: 17/06/2026

# 3 - class
# vamos criar a classe Calculadora, que tem os métodos somar, subtrair e pot para realizar as operações de soma, subtração e potência
class Calculadora:

  def somar(self, a, b):
    return a + b

  def subtrair(self, a, b):
    return a - b

  def pot(self, a, b):
    return a ** b

###########################
# usando a classe Calculadora para criar um objeto calculo e usando os métodos para realizar as operações de soma, subtração e potência

calculo = Calculadora()
print(f"10 + 20 = {calculo.somar(10, 20)}")
print(f"10 - 20 = {calculo.subtrair(10, 20)}")
print(f"2 ^ 7 = {calculo.pot(2, 7)}")

# usando um input para ler os valores a serem usados nas operações
valor1 = int(input("Digite o valor 1: "))
valor2 = int(input("Digite o valor 2: "))
print(f"{valor1} + {valor2} = {calculo.somar(valor1, valor2)}")
print(f"{valor1} - {valor2} = {calculo.subtrair(valor1, valor2)}")
print(f"{valor1} ^ {valor2} = {calculo.pot(valor1, valor2)}")
