import xmlrpc.client

s = xmlrpc.client.ServerProxy('http://localhost:8000')
x= int(input("entre o 1-valor: "))
y=int(input("entre o 2-valor: "))
n = int(input("Operação a realizard: "))
match(n):
    case 1:
        print("Soma = ",s.add(x,y))
    case 2:
        print("Subtração = ",s.sub(x,y))
    case 3:
        print("Divisão = ",s.div(x,y))
    case 4:
        print("Multiplicação = ",s.multi(x,y))
    case _:
        print("Não escolheu operação!")
