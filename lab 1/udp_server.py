import socket
import time

PORT = 5001
EXPECTED_STUDENTS = 2
NOTIFICATIONS = [
    "Exam starts at 10:00 AM",
    "Exam has started. Time remaining: 60 minutes",
    "Time remaining: 30 minutes",
    "Time remaining: 5 minutes",
    "Exam ended. Stop writing.",
]

with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as server:
    server.bind(("0.0.0.0", PORT))
    print(f"UDP notification server on port {PORT}, waiting for {EXPECTED_STUDENTS} students")

    students = []
    while len(students) < EXPECTED_STUDENTS:
        data, addr = server.recvfrom(1024)
        students.append(addr)
        print(f"{data.decode()} registered from {addr}")

    for message in NOTIFICATIONS:
        for addr in students:
            server.sendto(message.encode(), addr)
        print(f"Sent to {len(students)} students: {message}")
        time.sleep(2)
