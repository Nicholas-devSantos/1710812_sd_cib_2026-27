import json
import socket
import threading

HOST = "127.0.0.1"
PORT_B = 5002
PORT_C = 6003   # CORRIGIDO

lock = threading.Lock()
state = {}

def send_json(host, port, payload):
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.connect((host, port))
        s.sendall(json.dumps(payload).encode())

def try_compute(request_id):
    with lock:
        entry = state.get(request_id)
        if not entry:
            return

        if "r" in entry and "y" in entry:
            y1 = - entry["y"] + entry["r"]
            del state[request_id]
            print(f"[B] envia y1={y1} a [C]") 
            send_json(HOST, PORT_C, {   #  agora certo
                "type": "value",
                "source": "B",
                "request_id": request_id,
                "value": y1
            })
            print("*******************")

def handle(conn):
    msg = json.loads(conn.recv(4096).decode())
    request_id = msg["request_id"]

    with lock:
        if request_id not in state:
            state[request_id] = {}

    if msg["type"] == "r":
        state[request_id]["r"] = msg["value"]
        r=msg["value"]
        print(f"[B] recebe r={r}")

    elif msg["type"] == "y":
        state[request_id]["y"] = msg["value"]
        y=msg["value"]
        print(f"[B] recebe y={y}")

    try_compute(request_id)
    conn.close()

def start():
    s = socket.socket()
    s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)  
    s.bind((HOST, PORT_B))
    s.listen()
    s.settimeout(1.0)  # Timeout de 1 segundo
    print("[B] running")
    print("[B] Ctrl+C para terminar")
    try:
        while True:
            try:
                conn, _ = s.accept()
                threading.Thread(target=handle, args=(conn,), daemon=True).start()
            except socket.timeout:
                continue

    except KeyboardInterrupt:
        print("\n[B] Servidor interrompido pelo utilizador.")

    finally:
        s.close()
        print("[B] Socket fechado.")

start()