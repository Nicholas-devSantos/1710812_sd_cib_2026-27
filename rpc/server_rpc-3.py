from xmlrpc.server import SimpleXMLRPCServer
from xmlrpc.server import SimpleXMLRPCRequestHandler

# Restrict to a particular path.
class RequestHandler(SimpleXMLRPCRequestHandler):
    rpc_paths = ('/RPC2',)

# Create server
with SimpleXMLRPCServer(('localhost', 8000),
                        requestHandler=RequestHandler) as server:
    server.register_introspection_functions()

    def soma_cubo(n):
        resultado = sum(i ** 3 for i in range(1, n + 1))
        return resultado
    server.register_function(soma_cubo, 'cubos')   

    server.serve_forever()