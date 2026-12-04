import json
import random
import socket
import threading

HOST = "127.0.0.1"
PORT_A = 5001
PORT_B = 5002
PORT_C = 6003   

def send_json(host, port, payload):
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.connect((host, port))
        s.sendall(json.dumps(payload).encode())

def handle_client(conn):
    msg = json.loads(conn.recv(4096).decode())

    request_id = msg["request_id"]
    x = int(msg["value"])

    print(f"[A] recebe x={x}")

    r = random.randint(1, 1000)
    print(f"[A] envia r={r} a [B]")
    send_json(HOST, PORT_B, {
        "type": "r",
        "request_id": request_id,
        "value": r
    })

    x1 = x + r
    print(f"[A] envia x1={x1} a [C]")
    send_json(HOST, PORT_C, {   
        "type": "value",
        "source": "A",
        "request_id": request_id,
        "value": x1
    })
    
    print("************************")

    conn.close()

def start():
    s = socket.socket()
    s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)  
    s.bind((HOST, PORT_A))
    s.listen()
    s.settimeout(1.0)  # Timeout de 1 segundo
    print("[A] running")
    print("[A] Ctrl+C para terminar")
    print("[A] running")
    try:
        while True:
            try:
                conn, addr = s.accept()
                threading.Thread(target=handle_client, args=(conn,), daemon=True).start()
            except socket.timeout:
                continue

    except KeyboardInterrupt:
        print("\n[A] Servidor interrompido pelo utilizador.")

    finally:
        s.close()
        print("[A] Socket fechado.")
start()




