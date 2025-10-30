# Print do meu nome completo
print("Bem-vindos à empresa da Jaqueline Batista da Silva")

# Variável global para o ID dos funcionários
id_global = 3617324

# Lista para armazenar os funcionários cadastrados
lista_funcionarios = []

# Função para cadastrar um novo funcionário
def cadastrar_funcionario(id):
    nome = input("Por favor, entre com o nome do funcionário: ")
    setor = input("Por favor, entre com o setor do funcionário: ")
    salario = float(input("Por favor, entre com o salário do funcionário: "))

    # Criação do dicionário do funcionário
    funcionario = {
        'id': id,
        'nome': nome,
        'setor': setor,
        'salario': salario
    }

    # Adiciona o funcionário à lista
    lista_funcionarios.append(funcionario.copy())

# Função para consultar funcionários
def consultar_funcionarios():
    while True:
        # Menu de opções de consulta
        print("\n1. Consultar Todos os Funcionários")
        print("2. Consultar Funcionário por Id")
        print("3. Consultar Funcionário(s) por Setor")
        print("4. Retornar")

        opcao = input("Opção: ")

        if opcao == '1':
            # Consultar todos os funcionários
            print("\nTodos os funcionários:")
            for funcionario in lista_funcionarios:
                print(funcionario)
            input("Enter para retornar ao Menu Principal.")

        elif opcao == '2':
            # Consultar funcionário por ID
            id_consulta = int(input("ID do funcionário: "))
            encontrado = False
            for funcionario in lista_funcionarios:
                if funcionario['id'] == id_consulta:
                    print("\nFuncionário encontrado:")
                    print(funcionario)
                    encontrado = True
                    break
            if not encontrado:
                print("Funcionário não encontrado.")
            input("Enter para retornar ao Menu Principal.")

        elif opcao == '3':
            # Consultar funcionários por setor
            setor_consulta = input("Nome do setor a ser consultado: ")
            encontrados = False
            print(f"\nFuncionários do setor {setor_consulta}:")
            for funcionario in lista_funcionarios:
                if funcionario['setor'].lower() == setor_consulta.lower():
                    print(funcionario)
                    encontrados = True
            if not encontrados:
                print(f"Nenhum funcionário encontrado no setor {setor_consulta}.")
            input("Enter para retornar ao Menu Principal.")

        elif opcao == '4':
            # Retornar ao menu principal
            return

        else:
            print("Opção inválida. Por favor, digite uma opção válida.")

# Função para remover um funcionário
def remover_funcionario():
    while True:
        id_remover = int(input("ID do funcionário a ser removido: "))
        encontrado = False
        for funcionario in lista_funcionarios:
            if funcionario['id'] == id_remover:
                # Remove o funcionário da lista
                lista_funcionarios.remove(funcionario)
                print("Funcionário removido com sucesso.")
                encontrado = True
                print("Retornando ao Menu Principal...")
                input("\nPressione Enter para continuar.")
                break

        if encontrado:
            break
        else:
            print("ID inválido. Funcionário não encontrado.")

# Loop principal do programa
while True:
    print("\nMENU PRINCIPAL:")
    print("1. Cadastrar Funcionário")
    print("2. Consultar Funcionário")
    print("3. Remover Funcionário")
    print("4. Encerrar Programa")

    opcao_principal = input("Escolha uma opção: ")

    if opcao_principal == '1':
        # Incrementa o ID global e cadastra um novo funcionário
        id_global += 1
        cadastrar_funcionario(id_global)

    elif opcao_principal == '2':
        # Chama a função de consulta de funcionários
        consultar_funcionarios()

    elif opcao_principal == '3':
        # Chama a função de remoção de funcionários
        remover_funcionario()

    elif opcao_principal == '4':
        # Encerra o programa
        print("Encerrando o programa...")
        break

    else:
        print("Opção inválida. Por favor, escolha uma opção válida.")
