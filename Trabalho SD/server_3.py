import socketserver
import threading
from xmlrpc.server import SimpleXMLRPCServer

HOST = "127.0.0.1"
PORT_C = 6003
P = 2**61 - 1

lock = threading.Lock()
values = {}
results = {}

class ThreadedServer(socketserver.ThreadingMixIn, SimpleXMLRPCServer):
    daemon_threads = True
    allow_reuse_address = True

def set_value(request_id, label, value):
    if label not in ("A", "B"):
        return False

    with lock:
        entry = values.setdefault(request_id, {})
        entry[label] = int(value)
        print(f"[C] recebe {label}={value}")

        if "A" in entry and "B" in entry:
            d = (entry["A"] - entry["B"]) % P
            if d > P // 2:
                d -= P
            z = abs(d)

            results[request_id] = str(z)
            del values[request_id]
            print(f"[C] |x - y| = {z}")
            print("*****************")
    return True

def get(request_id):
    with lock:
        z = results.get(request_id)
    return z if z is not None else "waiting"

def start():
    server = ThreadedServer((HOST, PORT_C), logRequests=False, allow_none=True)
    server.register_function(set_value, "set_value")
    server.register_function(get, "get")
    print("[C] running")
    print("[C] Ctrl+C para terminar")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\n[C] Servidor interrompido pelo utilizador.")
    finally:
        server.server_close()
        print("[C] Socket fechado.")

start()
