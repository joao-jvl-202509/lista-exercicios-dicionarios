contatos = {
    "João": "47999999999",
    "Maria": "47988888888"
}

contatos["Pedro"] = "47977777777"

contatos.pop("Maria")

contatos["João"] = "47966666666"

if "João" in contatos:
    print("Contato encontrado")
else:
    print("Contato não encontrado")

print(contatos)