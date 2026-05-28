id="z6w1pc"
import socket
from datetime import datetime

HOST = '127.0.0.1'
PORT = 5000

def logger(func):
    def wrapper(client_socket, client_address, request):
        with open("access_log.txt", "a") as log:
            log.write(
                f"{datetime.now()} | IP: {client_address[0]} | REQUEST: {request}\n"
            )

        return func(client_socket, client_address, request)

    return wrapper

@logger
def middleware(client_socket, client_address, request):
    try:
        with open(request, "r") as file:
            data = file.read()
    except:
        data = "Fajl nije pronađen."

    client_socket.send(data.encode())

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

server.bind((HOST, PORT))
server.listen(5)

while True:
    client_socket, client_address = server.accept()

    request = client_socket.recv(1024).decode()

    middleware(client_socket, client_address, request)

    client_socket.close()
