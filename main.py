import json
import os

FICHEIRO = "tarefas.json"


def carregar_tarefas():
    if os.path.exists(FICHEIRO):
        with open(FICHEIRO, "r", encoding="utf-8") as f:
            return json.load(f)
    return []


def guardar_tarefas(tarefas):
    with open(FICHEIRO, "w", encoding="utf-8") as f:
        json.dump(tarefas, f, ensure_ascii=False, indent=2)


def mostrar_tarefas(tarefas):
    if not tarefas:
        print("Ainda não há tarefas na lista.")
    else:
        for i, tarefa in enumerate(tarefas, start=1):
            estado = "x" if tarefa["feita"] else " "
            print(f"{i}. [{estado}] {tarefa['texto']}")


def adicionar_tarefa(tarefas):
    texto = input("Nova tarefa: ")
    tarefas.append({"texto": texto, "feita": False})
    print("Tarefa adicionada!")


def escolher_tarefa(tarefas):
    try:
        numero = int(input("Número da tarefa: "))
    except ValueError:
        print("Tens de escrever um número.")
        return None

    if 1 <= numero <= len(tarefas):
        return numero - 1
    print("Esse número não existe.")
    return None


def marcar_tarefa_feita(tarefas):
    indice = escolher_tarefa(tarefas)
    if indice is not None:
        tarefas[indice]["feita"] = True
        print("Tarefa marcada como feita!")


def remover_tarefa(tarefas):
    indice = escolher_tarefa(tarefas)
    if indice is not None:
        removida = tarefas.pop(indice)
        print(f"Removida: {removida['texto']}")

def editar_tarefa(tarefas):
    indice = escolher_tarefa(tarefas)
    if indice is None:
        return
    
    tarefa = tarefas[indice]
    print(f"Texto atual: {tarefa['texto']}")
    novo = input("Novo texto (Enter para manter): ").strip()
    if novo:
        tarefa['texto'] = novo
        print("Tarefa atualizada!")
    else:
        print("Nada foi alterado")
    if tarefa['feita']:
        print("Esta tarefa está marcada como feita.")
        print("1. Manter como feita")
        print("2. Desmarcar (voltar a por fazer)")
        escolha = input("Escolhe uma opção: ")
        if escolha == "2":
            tarefa['feita'] = False
            print("Tarefa desmarcada.")

    print("Tarefa atualizada!")

def main():
    tarefas = carregar_tarefas()

    while True:
        print("\n--- Lista de Tarefas ---")
        print("1. Ver tarefas")
        print("2. Adicionar tarefa")
        print("3. Marcar como feita")
        print("4. Remover tarefa")
        print("5. Editar tarefa")
        print("0. Sair")
        opcao = input("Escolhe uma opção: ")

        if opcao == "1":
            mostrar_tarefas(tarefas)
        elif opcao == "2":
            adicionar_tarefa(tarefas)
        elif opcao == "3":
            marcar_tarefa_feita(tarefas)
        elif opcao == "4":
            remover_tarefa(tarefas)
        elif opcao == "5":
            editar_tarefa(tarefas)
        elif opcao == "0":
            guardar_tarefas(tarefas)
            print("Até à próxima!")
            break
        else:
            print("Opção inválida!")


if __name__ == "__main__":
    main()