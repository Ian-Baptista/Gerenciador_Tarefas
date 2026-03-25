# importar modulo JSON para trabalhar com dados
import json

# carregar tarefas
try:
     with open("tarefas.json","r") as arquivo:
         tarefas = json.load(arquivo)
except:          
 tarefas = []

# menu de interacao simples
while True:
    print("\n===== MENU =====")
    print("1 - Adicionar tarefa")
    print("2 - Listar tarefas")
    print("3 - Concluir tarefa")
    print("4 - Remover tarefa")
    print("0 - Sair")

    opcao = input("Escolha: ")

    # adicionar tarefa
    if opcao == "1":
        descricao = input("Digite a tarefa: ")
        tarefa = {"descricao": descricao,"concluida": False}
        tarefas.append(tarefa)
        print("Tarefa adicionada!")

    # listar tarefas
    elif opcao == "2":
        if not tarefas:
            print("Nenhuma tarefa encontrada")
        else:
            for i,tarefas in enumerate(tarefas):
                status = "✔" if tarefa["concluida"] else "❌"
                print(f"{i} - {tarefa["descricao"]}[{status}]")

    # concluir tarefa 
    elif opcao == "3":
        indice = int(input("Digite o número de uma tarefa: "))
        if 0 <= indice < len(tarefas):
            tarefas[indice]["concluida"] = True
            print("Tarefa concluída!")
        else: print("Índice inválido!")

    # remover tarefa 
    elif opcao == "4":
        indice = int(input("Digite o numero da tarefa: ")) 
        if 0 <= indice <  len(tarefas):
            tarefas.pop(indice)
            print("Tarefa removida!")
        else: print("Índice inválido!")

    # sair do loop
    elif opcao == "0":
        print("Saindo")
        break
    
    # salvar tarefas
    with open("tarefas.json","w") as arquivo:
        json.dump(tarefas, arquivo, indent=4)








