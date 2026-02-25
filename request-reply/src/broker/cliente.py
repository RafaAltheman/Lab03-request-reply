import zmq
import json

context = zmq.Context()
socket = context.socket(zmq.REQ)
socket.connect("tcp://broker:5555")

while True:
    print("\n1 - Adicionar")
    print("2 - Remover")
    print("3 - Listar")
    print("0 - Sair")

    op = input("Escolha: ")

    if op == "0":
        break

    if op == "1":
        texto = input("Digite a tarefa: ")
        req = {"op": "add", "text": texto}

    elif op == "2":
        tid = int(input("Digite o ID: "))
        req = {"op": "remove", "id": tid}

    elif op == "3":
        req = {"op": "list"}

    else:
        print("Opção inválida")
        continue

    socket.send_string(json.dumps(req))
    resposta = socket.recv_string()
    print("Resposta do servidor:", resposta)