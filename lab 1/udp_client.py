import socket
import sys

SERVER = ("127.0.0.1", 5001)

student_id = sys.argv[1]

with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as client:
    client.sendto(student_id.encode(), SERVER)
    print(f"{student_id} waiting for notifications...")
    while True:
        data, _ = client.recvfrom(1024)
        message = data.decode()
        print("Notification:", message)
        if message.startswith("Exam ended"):
            break
