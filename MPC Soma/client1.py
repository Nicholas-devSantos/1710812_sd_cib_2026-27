import json
import socket
import time
import uuid

HOST = "127.0.0.1"
PORT_A = 5001
PORT_B = 5002
PORT_C = 6003  

def send(host, port, payload):
    s = socket.socket()
    s.connect((host, port))
    s.send(json.dumps(payload).encode())
    return s

def main():
    # inputs
    x = int(input("x: "))
    y = int(input("y: "))

    request_id = str(uuid.uuid4())
    print("[CLIENT] request_id:", request_id)

    # enviar x para A
    send(HOST, PORT_A, {
        "type": "x",
        "request_id": request_id,
        "value": x
    }).close()

    print("[CLIENT] enviado x para A")

    # enviar y para B
    send(HOST, PORT_B, {
        "type": "y",
        "request_id": request_id,
        "value": y
    }).close()

    print("[CLIENT] enviado y para B")

    # polling ao servidor C
    for _ in range(20):
        s = send(HOST, PORT_C, {
            "type": "get",
            "request_id": request_id
        })

        response = s.recv(1024).decode()
        s.close()

        if response != "waiting":
            print(type(response))
            print("\n Resultado final:", response)
            return

        time.sleep(0.5)

    print("\n Timeout: não houve resposta")


if __name__ == "__main__":
    main()