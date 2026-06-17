# autor: michel
# data: 17/06/2026

# 2 - class
# classe é um molde para criar objetos, ela define as características e comportamentos dos objetos que serão criados a partir dela
# vamos criar a classe Automovel, que tem as características preco e cor
class Automovel:
  preco = 10
  cor = "Azul"
  
########################
# usando a classe Automovel para criar dois objetos, carro1 e carro2, e imprimindo a cor dos carros
carro1 = Automovel() # criando o objeto carro1 a partir da classe Automovel 
carro2 = Automovel()
print(f"cor do carro 1 = {carro1.cor}") # imprimindo a cor do carro 1
print(f"cor do carro 2 = {carro2.cor}")
carro2.cor = "branco" # alterando a cor do carro 2 para branco 
print(f"cor do carro 2 = {carro2.cor}")