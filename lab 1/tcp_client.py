import socket
import sys

SERVER = ("127.0.0.1", 5000)

student_id, password = sys.argv[1], sys.argv[2]

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client:
    client.connect(SERVER)

    client.sendall(f"LOGIN {student_id} {password}".encode())
    print("Server:", client.recv(1024).decode())

    client.sendall(b"SUBMIT Q1=A Q2=C Q3=B")
    print("Server:", client.recv(1024).decode())
