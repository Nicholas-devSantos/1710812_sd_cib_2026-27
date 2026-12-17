import secrets
import socketserver
from xmlrpc.client import ServerProxy
from xmlrpc.server import SimpleXMLRPCServer

HOST = "127.0.0.1"
PORT_A = 5001
PORT_B = 5002
PORT_C = 6003
P = 2**61 - 1

class ThreadedServer(socketserver.ThreadingMixIn, SimpleXMLRPCServer):
    daemon_threads = True
    allow_reuse_address = True

def set_x(request_id, x):
    x = int(x)
    print(f"[A] recebe x={x}")

    r = secrets.randbelow(P)
    b = secrets.randbits(1)

    print(f"[A] envia r={r} b={b} a [B]")
    with ServerProxy(f"http://{HOST}:{PORT_B}/", allow_none=True) as b_proxy:
        b_proxy.set_r_b(request_id, str(r), str(b))

    x1 = (x + r) % P
    label = "A" if b == 0 else "B"

    print(f"[A] envia {label}={x1} a [C]")
    with ServerProxy(f"http://{HOST}:{PORT_C}/", allow_none=True) as c_proxy:
        c_proxy.set_value(request_id, label, str(x1))

    print("************************")
    return True

def start():
    server = ThreadedServer((HOST, PORT_A), logRequests=False, allow_none=True)
    server.register_function(set_x, "set_x")
    print("[A] running")
    print("[A] Ctrl+C para terminar")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\n[A] Servidor interrompido pelo utilizador.")
    finally:
        server.server_close()
        print("[A] Socket fechado.")

start()
