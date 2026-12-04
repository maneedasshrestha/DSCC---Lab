import socket
import threading
import time

from exam_data import STUDENTS

HOST, PORT = "0.0.0.0", 5000


def handle_client(conn, addr):
    name = threading.current_thread().name
    print(f"[{name}] Connected: {addr}")
    student_id = None
    with conn:
        while data := conn.recv(1024):
            command, *args = data.decode().split()
            time.sleep(2)
            if command == "LOGIN" and len(args) == 2 and STUDENTS.get(args[0]) == args[1]:
                student_id = args[0]
                reply = f"Login successful. Welcome {student_id}"
            elif command == "LOGIN":
                reply = "Invalid student ID or password"
            elif command == "SUBMIT" and student_id:
                reply = f"Answers received from {student_id}: {' '.join(args)}"
            else:
                reply = "Please login first"
            print(f"[{name}] {command} -> {reply}")
            conn.sendall(reply.encode())
    print(f"[{name}] Disconnected: {addr}")


with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server.bind((HOST, PORT))
    server.listen()
    print(f"TCP exam server listening on port {PORT}")
    while True:
        conn, addr = server.accept()
        threading.Thread(target=handle_client, args=(conn, addr), daemon=True).start()
