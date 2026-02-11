nome_alunos = ["Seu Antonio", "Idalguinho", "Fefe", "Uillian", "Eztefania", "Lukinha", "Rapaizinho de Rosa", "Didi", "Lenadrinho do Gr@u", "Lele"]

print(f"{nome_alunos[0]}")

for aluno in nome_alunos:
    print(aluno)


veiculos =["Fusca", "Doublo", "Marea Turbo", "Uno", "Gol Bolinha", "Tiggo", "Chevette", "D20" , "Celta do Felipe", "Veraneio"]

#Outros Carros: Nome do Carro = Carro legal
# Uno , Fusca e Celta do Fefe: Nome do Carro + Carro Clássico

for veiculo in veiculos:
    if veiculo in ("Uno", "Fusca", "Celta do Felipe"):
     print(f"{veiculo} Carro clássico!")
    
    else:
       print(f"{veiculo} carro legal!")
