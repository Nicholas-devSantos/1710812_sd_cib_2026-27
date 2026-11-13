from xmlrpc.server import SimpleXMLRPCServer
from xmlrpc.server import SimpleXMLRPCRequestHandler

# Restrict to a particular path.
class RequestHandler(SimpleXMLRPCRequestHandler):
    rpc_paths = ('/RPC2',)

# Create server
with SimpleXMLRPCServer(('localhost', 8000),
                        requestHandler=RequestHandler) as server:
    server.register_introspection_functions()
    def add1(x,y):
        resultado = x + y
        return resultado
    server.register_function(add1, 'add')

    def sub1(x,y):
        resultado = x - y
        return resultado
    server.register_function(sub1, 'sub')

    def div1(x,y):
        if y == 0:
            return -1
        return x / y
    server.register_function(div1, 'div')

    def multi1(x,y):
        resultado = x * y
        return resultado
    server.register_function(multi1, 'multi') 

    server.serve_forever()
