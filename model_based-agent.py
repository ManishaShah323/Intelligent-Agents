A = (0, 0)
B = (1, 0)

# Internal memory (model of world)
state = {
    A: "Unknown",
    B: "Unknown",
    "agent_location": None,
}


def match_rule(memory, location):
    # Standard rule order

    # 1. If both rooms are known clean -> NoOp
    if memory[A] == "Clean" and memory[B] == "Clean":
        return "NoOp"

    # 2. If current room is dirty -> Clean
    if memory[location] == "Dirty":
        return "Clean"

    # 3. Otherwise move to the other room
    if location == A:
        return "Right"

    return "Left"


def update_state(state, location, status):
    state["agent_location"] = location
    state[location] = status
    return state


def model_based_reflex_agent(percept):
    global state

    location, status = percept

    # Update internal model from current percept
    state = update_state(state, location, status)

    # Select action from rules
    action = match_rule(state, location)

    return action


def run():
    print(model_based_reflex_agent((A, "Dirty")), state)
    print(model_based_reflex_agent((A, "Clean")), state)
    print(model_based_reflex_agent((B, "Dirty")), state)
    print(model_based_reflex_agent((B, "Clean")), state)


run()