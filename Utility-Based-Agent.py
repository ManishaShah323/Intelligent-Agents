A = (0, 0)
B = (1, 0)

state = {
    A: "Unknown",
    B: "Unknown",
    "agent_location": None,
}

goal = {
    A: "Clean",
    B: "Clean",
}


def update_state(memory, percept):
    location, status = percept
    memory["agent_location"] = location
    memory[location] = status
    return memory


def possible_actions(state):
    location = state["agent_location"]
    actions = ["NoOp"]

    if state[location] == "Dirty":
        actions.append("Clean")

    if location == A:
        actions.append("Right")
    else:
        actions.append("Left")

    return actions


def predict_next_state(memory, action):
    predicted = memory.copy()
    location = predicted["agent_location"]

    if action == "Clean":
        predicted[location] = "Clean"

    elif action == "Right":
        predicted["agent_location"] = B

    elif action == "Left":
        predicted["agent_location"] = A

    return predicted


def utility(memory):
    score = 0
    if memory[A] == "Clean":
        score += 10
    if memory[B] == "Clean":
        score += 10
    return score


def expected_utility(memory, action):
    predicted = predict_next_state(memory, action)
    score = utility(predicted)

    if action in ("Left", "Right"):
        score -= 1

    if action == "NoOp" and not (predicted[A] == goal[A] and predicted[B] == goal[B]):
        score -= 5

    return score


def utility_based_agent(percept):
    global state

    state = update_state(state, percept)

    actions = possible_actions(state)

    best_action = max(actions, key=lambda action: expected_utility(state, action))

    return best_action


def run():
    print(utility_based_agent((A, "Dirty")), state.copy())
    print(utility_based_agent((A, "Clean")), state.copy())
    print(utility_based_agent((B, "Dirty")), state.copy())
    print(utility_based_agent((B, "Clean")), state.copy())


run()