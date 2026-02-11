'''
Tipo de dado - Python

* Int= Número inteiros
* Float = Números quebrados - flutuantes
* String = Textos
* Boolean = Afirmação (TRUE OR FALSE)

- List = Lista
Uma coleção de valores que podemos guardar juntos em uma única variável


'''

numerosMegaSena= [23, 10, 15, 24, 22, 16]
mochila = ["Caderno", "Celular", "Sombrinha", "Garrafa", "Roupa", "Notebook", "Sapato", 200,"Chiclete"]
compras = ["Arroz", "Brocolis", "Frango", "Vinho", "Abacaxi"]

print(compras[2])
print(compras[0])
print(compras[4])

item = input("Qual item?")

compras.append("Guaraná")
compras.append("Macarrão")

compras.remove("Guaraná")

print(len("Bianca é uma diva!"))

print(compras)



'''
1. Cada item da lista ocupa um posição
2. Cada posição tem um número que chamamos  de índice
3. Item é identificado pela posição

// Compras 5 Itens:

0: Arroz
1: Brocolis
2: Frango
3: Vinho
4: Abacaxi

'''
