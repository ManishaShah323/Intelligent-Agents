# Locations as coordinates
A = (0, 0)
B = (0, 1)
C = (1, 1)

# Environment
environment = {
    A: 'Dirty',
    B: 'Dirty',
    C: 'Dirty'
}

# Data-driven table
table = {
    (A, 'Dirty'): 'CLEAN',
    (A, 'Clean'): 'RIGHT',

    (B, 'Dirty'): 'CLEAN',
    (B, 'Clean'): 'RIGHT',

    (C, 'Dirty'): 'CLEAN',
    (C, 'Clean'): 'LEFT',
}

# Movement rules
def move(location, action):
    if location == A and action == 'RIGHT':
        return B
    elif location == B:
        if action == 'LEFT':
            return A
        elif action == 'RIGHT':
            return C
    elif location == C and action == 'LEFT':
        return B
    return location


# Agent
def agent(location):
    status = environment[location]
    return table[(location, status)]


# Run simulation
def run(start):
    location = start

    for step in range(10):
        action = agent(location)

        print(f"Location: {location}, Status: {environment[location]}, Action: {action}")

        if action == 'CLEAN':
            environment[location] = 'Clean'
        else:
            location = move(location, action)

        # Goal check
        if all(v == 'Clean' for v in environment.values()):
            print("\n All locations are clean!")
            break


# Start from B
run(B)