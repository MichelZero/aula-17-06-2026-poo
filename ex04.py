# autor: michel
# data: 17/06/2026

# 3 - class
class Calculadora:

  def somar(self, a, b):
    return a + b

  def subtrair(self, a, b):
    return a - b

  def pot(self, a, b):
    return a ** b

###########################

calculo = Calculadora()
print(f"10 + 20 = {calculo.somar(10, 20)}")
print(f"10 - 20 = {calculo.subtrair(10, 20)}")
print(f"2 ^ 7 = {calculo.pot(2, 7)}")