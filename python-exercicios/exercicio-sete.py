alunos = {
    "João": [8, 9, 7],
    "Maria": [6, 5, 7],
    "Pedro": [9, 10, 8],
    "Ana": [7, 8, 9]
}

for nome, notas in alunos.items():
    media = sum(notas) / len(notas)
    print(f"{nome} - Média: {media}")
    if media > 7:
        print("Aluno com média acima de 7")