# autor: michel
# data: 17/06/2026

# 1 - funções
# função para somar dois valores

def soma(valor1, valor2):
  return valor1 + valor2


########################################
# usando a função soma para somar 10 + 20

retorno = soma(10, 20)
print(f"retorno = {retorno}")

# usando input para ler os valores a serem somados
valor1 = int(input("Digite o valor 1: "))
valor2 = int(input("Digite o valor 2: "))
retorno = soma(valor1, valor2)
print(f"retorno = {retorno}")
