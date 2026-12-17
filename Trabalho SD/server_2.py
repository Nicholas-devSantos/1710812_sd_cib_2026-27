import socketserver
import threading
from xmlrpc.client import ServerProxy
from xmlrpc.server import SimpleXMLRPCServer

HOST = "127.0.0.1"
PORT_B = 5002
PORT_C = 6003
P = 2**61 - 1

lock = threading.Lock()
state = {}

class ThreadedServer(socketserver.ThreadingMixIn, SimpleXMLRPCServer):
    daemon_threads = True
    allow_reuse_address = True

def try_compute(request_id):
    with lock:
        entry = state.get(request_id)
        if not entry or "y" not in entry or "r" not in entry or "b" not in entry:
            return None
        y1 = (entry["y"] + entry["r"]) % P
        label = "B" if entry["b"] == 0 else "A"
        del state[request_id]
        return label, y1

def send_to_c(request_id):
    result = try_compute(request_id)
    if result:
        label, y1 = result
        print(f"[B] envia {label}={y1} a [C]")
        with ServerProxy(f"http://{HOST}:{PORT_C}/", allow_none=True) as c_proxy:
            c_proxy.set_value(request_id, label, str(y1))
        print("*******************")

def set_y(request_id, y):
    with lock:
        entry = state.setdefault(request_id, {})
        entry["y"] = int(y)
    print(f"[B] recebe y={y}")
    send_to_c(request_id)
    return True

def set_r_b(request_id, r, b):
    with lock:
        entry = state.setdefault(request_id, {})
        entry["r"] = int(r)
        entry["b"] = int(b)
    print(f"[B] recebe r={r} b={b}")
    send_to_c(request_id)
    return True

def start():
    server = ThreadedServer((HOST, PORT_B), logRequests=False, allow_none=True)
    server.register_function(set_y, "set_y")
    server.register_function(set_r_b, "set_r_b")
    print("[B] running")
    print("[B] Ctrl+C para terminar")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\n[B] Servidor interrompido pelo utilizador.")
    finally:
        server.server_close()
        print("[B] Socket fechado.")

start()
