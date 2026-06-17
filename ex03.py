# autor: michel
# data: 17/06/2026

# 3 - class
# vamos criar a classe Calculadora, que tem o método soma para somar dois valores

class Calculadora: 

  def soma(self, a, b):
    return a + b

###########################
# usando a classe Calculadora para criar um objeto calculo e usando o método soma para somar 10 + 20
soma1 = Calculadora()
print(f"10 + 20 = {soma1.soma(10, 20)}")

# usando um input para ler os valores a serem somados
valor1 = int(input("Digite o valor 1: "))
valor2 = int(input("Digite o valor 2: "))
print(f"{valor1} + {valor2} = {soma1.soma(valor1, valor2)}")

