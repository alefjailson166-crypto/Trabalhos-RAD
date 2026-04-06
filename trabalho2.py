alunos = [
    
]

while True:
    print("\n1 - Cadastrar aluno")
    print("2 - Listar alunos")
    print("3 - Buscar aluno")
    print("4 - Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        nome = input("Nome: ")
        idade = int(input("Idade: "))
        nota = float(input("Nota: "))

        aluno = {
            "nome": nome,
            "idade": idade,
            "nota": nota
        }

        alunos.append(aluno)
        print("Aluno cadastrado com sucesso!")

    elif opcao == "2":
        if len(alunos) == 0:
            print("Nenhum aluno cadastrado.")
        else:
            for aluno in alunos:
                print(f"Nome: {aluno['nome']} | Idade: {aluno['idade']} | Nota: {aluno['nota']}")

    elif opcao == "3":
        busca = input("Digite o nome do aluno: ")
        encontrado = False

        for aluno in alunos:
            if aluno["nome"] == busca:
                print(f"Encontrado: {aluno}")
                encontrado = True

        if not encontrado:
            print("Aluno não encontrado.")

    elif opcao == "4":
        print("Encerrando...")
        break

    else:
        print("Opção inválida!")