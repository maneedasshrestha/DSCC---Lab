import sys

PROCESSES = [1, 2, 3, 4, 5]
CRASHED = {5}


def next_alive(process):
    while True:
        process = PROCESSES[(PROCESSES.index(process) + 1) % len(PROCESSES)]
        if process not in CRASHED:
            return process
        print(f"P{process} has crashed, skipped")


def pass_around(initiator, label):
    visited = []
    process = initiator
    while process not in visited:
        visited.append(process)
        receiver = next_alive(process)
        print(f"P{process} -> P{receiver}: {label(visited)}")
        process = receiver
    return visited


def ring_election(initiator):
    visited = pass_around(initiator, lambda ids: f"ELECTION {ids}")
    leader = max(visited)
    print(f"P{initiator} picks the highest ID: P{leader}")
    informed = pass_around(initiator, lambda ids: f"COORDINATOR P{leader}")
    return leader, len(visited) + len(informed)


initiator = int(sys.argv[1]) if len(sys.argv) > 1 else 2
if initiator not in PROCESSES or initiator in CRASHED:
    sys.exit(f"P{initiator} is not a running process")

leader, messages = ring_election(initiator)
assert leader == max(set(PROCESSES) - CRASHED)
print(f"Leader: P{leader}, messages sent: {messages}")
