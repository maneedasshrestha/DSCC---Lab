import sys

PROCESSES = [1, 2, 3, 4, 5]
CRASHED = {5}


def bully_election(initiator):
    messages = 0
    electing = [initiator]
    for process in electing:
        higher = [p for p in PROCESSES if p > process]
        alive = [p for p in higher if p not in CRASHED]
        for p in higher:
            print(f"P{process} -> P{p}: ELECTION")
        for p in alive:
            print(f"P{p} -> P{process}: OK")
        messages += len(higher) + len(alive)
        electing += [p for p in alive if p not in electing]

    leader = electing[-1]
    print(f"P{leader} gets no OK, so it becomes the leader")
    for p in PROCESSES:
        if p < leader:
            print(f"P{leader} -> P{p}: COORDINATOR")
            messages += 1
    return leader, messages


initiator = int(sys.argv[1]) if len(sys.argv) > 1 else 2
if initiator not in PROCESSES or initiator in CRASHED:
    sys.exit(f"P{initiator} is not a running process")

leader, messages = bully_election(initiator)
assert leader == max(set(PROCESSES) - CRASHED)
print(f"Leader: P{leader}, messages sent: {messages}")
