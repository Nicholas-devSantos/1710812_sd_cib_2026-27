import json
import socket
import threading

HOST = "127.0.0.1"
PORT_C = 6003

lock = threading.Lock()
values = {}   # guarda valores recebidos de A e B
results = {}  # guarda resultado final


def handle(conn):
    try:
        data = conn.recv(4096)
        if not data:
            return

        msg = json.loads(data.decode())
        request_id = msg.get("request_id")

        if not request_id:
            return

        # =========================
        # Receber valores de A ou B
        # =========================
        if msg.get("type") == "value":
            source = msg.get("source")
            value = msg.get("value")

            if source not in ("A", "B"):
                return

            with lock:
                if request_id not in values:
                    values[request_id] = {}

                values[request_id][source] = value

                print(f"[C] recebe {source}={value}")

                # já temos os dois valores?
                if "A" in values[request_id] and "B" in values[request_id]:
                    A = values[request_id]["A"]
                    B = values[request_id]["B"]

                    winner=A-B

                    results[request_id] = str(winner)
                    del values[request_id]

                    print(f"[C] soma =: {winner}")
                    print("*****************")

            conn.send(b"ok")

        # =========================
        # Cliente pede resultado
        # =========================
        elif msg.get("type") == "get":
            with lock:
                winner = results.get(request_id)

            if winner:
                conn.send(winner.encode())
            else:
                conn.send(b"waiting")

    except Exception as e:
        print("[C] erro:", e)

    finally:
        conn.close()


def start():
    s = socket.socket()
    
    s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    
    s.bind((HOST, PORT_C))
    s.listen()
    s.settimeout(1.0)  # Timeout de 1 segundo
    print("[A] running")
    print("[C] running on port", PORT_C)

    try:
        while True:
            try:
                conn, addr = s.accept()
                threading.Thread(target=handle, args=(conn,), daemon=True).start()
            except socket.timeout:
                continue

    except KeyboardInterrupt:
        print("\n[C] Servidor interrompido pelo utilizador.")

    finally:
        s.close()
        print("[C] Socket fechado.")


if __name__ == "__main__":
    start()