# autor: michel
# data: 17/06/2026

# 2 - class
class Automovel:
  preco = 10
  cor = "Azul"
  
########################
carro1 = Automovel()
carro2 = Automovel()
print(f"cor do carro 1 = {carro1.cor}")
print(f"cor do carro 2 = {carro2.cor}")
carro2.cor = "branco"
print(f"cor do carro 2 = {carro2.cor}")