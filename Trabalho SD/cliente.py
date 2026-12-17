import time
import uuid
from xmlrpc.client import ServerProxy

HOST = "127.0.0.1"
PORT_A = 5001
PORT_B = 5002
PORT_C = 6003
P = 2**61 - 1
LIMITE = P // 2

def main():
    x = int(input("x: "))
    y = int(input("y: "))

    request_id = str(uuid.uuid4())
    print("[CLIENT] request_id:", request_id)

    with ServerProxy(f"http://{HOST}:{PORT_A}/", allow_none=True) as a:
        a.set_x(request_id, str(x))
    print("[CLIENT] enviado x para A")

    with ServerProxy(f"http://{HOST}:{PORT_B}/", allow_none=True) as b:
        b.set_y(request_id, str(y))
    print("[CLIENT] enviado y para B")

    with ServerProxy(f"http://{HOST}:{PORT_C}/", allow_none=True) as c:
        for _ in range(20):
            response = c.get(request_id)
            if response != "waiting":
                print("\n Resultado final:", response)
                return
            time.sleep(0.5)

    print("\n Timeout: não houve resposta")

if __name__ == "__main__":
    main()
