import socket

HOST = '127.0.0.1'
PORT = 4444

s = socket.socket()
s.connect((HOST, PORT))

while True:
    command = input("Send command: ")

    if command.lower() == "exit":
        s.send(command.encode())
        break

    s.send(command.encode())

s.close()
