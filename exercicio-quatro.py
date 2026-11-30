pessoas = [
    {"nome": "Ana", "idade": 25},
    {"nome": "Bruno", "idade": 30},
    {"nome": "Clara", "idade": 22}
]

print("Segunda pessoa:")
print(pessoas[1]["nome"])

print("Todas as idades:")

for pessoa in pessoas:
    print(pessoa["idade"])

print("Informações:")

for pessoa in pessoas:
    print(f'{pessoa["nome"]} tem {pessoa["idade"]} anos')