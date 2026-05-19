# Inicializa uma lista vazia para armazenar as tarefas do usuário
tarefas = []

# O loop 'while True' mantém o programa rodando continuamente até que o usuário escolha sair
while True:
    print('\n--- Menu de Tarefas ---')
    print('1 - Adicionar tarefa')
    print('2 - Ver tarefas')
    print('3 - Remover tarefas')
    print('4 - Sair')

    opcoa = input('Escolha uma opção: ')
    
    # Opção 1: Adiciona um novo item à lista
    if opcoa == '1':
        tarefa = input('Digite a tarefa: ')
        tarefas.append(tarefa)
        print('Tarefa adicionada com sucesso!')

    # Opção 2: Exibe as tarefas cadastradas ou informa se a lista estiver vazia
    elif opcoa == '2':
        print('\nLista de Tarefas:')
        if len(tarefas) == 0:
            print('Nenhuma tarefa cadastrada no momento.')
        else:
            # Usamos enumerate para exibir o índice (número da tarefa) automaticamente
            for i, tarefa_item in enumerate(tarefas, start=1):
                print(f'{i}. {tarefa_item}')

    # Opção 3: Remove uma tarefa baseada no índice escolhido pelo usuário
    elif opcoa == '3':
        # Subtraímos 1 porque o índice das listas no Python começa em 0
        try:
            numero = int(input('Número da tarefa para remover: '))
            tarefas.pop(numero - 1)
            print('Tarefa removida!')
        except (ValueError, IndexError):
            print('Erro: Por favor, insira um número válido que esteja na lista.')

    # Opção 4: Encerra o loop e finaliza o programa
    elif opcoa == '4':
        print('Encerrando programa...')
        break
        
    # Lida com entradas que não correspondem às opções do menu
    else:
        print('Opção inválida! Tente novamente.')