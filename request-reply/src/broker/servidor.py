import zmq
import json

context = zmq.Context()
socket = context.socket(zmq.REP)
socket.connect("tcp://broker:5556")

tarefas = []
proximo_id = 1

while True:
    mensagem = socket.recv_string()
    requisicao = json.loads(mensagem)

    if requisicao["op"] == "add":
        tarefa = {"id": proximo_id, "texto": requisicao["text"]}
        tarefas.append(tarefa)

        resposta = {
            "status": "ok",
            "mensagem": f"Tarefa adicionada com ID {proximo_id}"
        }

        proximo_id += 1

    elif requisicao["op"] == "remove":
        tarefas = [t for t in tarefas if t["id"] != requisicao["id"]]

        resposta = {
            "status": "ok",
            "mensagem": "Tarefa removida com sucesso"
        }

    elif requisicao["op"] == "list":
        resposta = {
            "status": "ok",
            "tarefas": tarefas
        }

    else:
        resposta = {
            "status": "erro",
            "mensagem": "Operação inválida"
        }

    socket.send_string(json.dumps(resposta))