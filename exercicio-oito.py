estoque = {
    "Notebook": 10,
    "Mouse": 20,
    "Teclado": 15
}

estoque["Monitor"] = 8

estoque["Mouse"] = 25

for produto, quantidade in estoque.items():
    print(f"{produto}: {quantidade} unidades")

estoque.pop("Teclado")

print("Estoque atualizado:")
print(estoque)