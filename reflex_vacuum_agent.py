A = (0, 0)
B = (0, 1)
C = (1, 1)

def reflex_vacuum_agent(percept):
    location, status = percept
    
    # Clean if dirty
    if status == 'Dirty':
        return 'Clean'
    
    # Movement logic (cycle A → B → C → A)
    elif location == A:
        return 'Right'   
    elif location == B:
        return 'Right'   
    elif location == C:
        return 'Left'    

def run():
    print(reflex_vacuum_agent((A, 'Dirty')))
    print(reflex_vacuum_agent((A, 'Clean')))
    print(reflex_vacuum_agent((B, 'Dirty')))
    print(reflex_vacuum_agent((B, 'Clean')))
    print(reflex_vacuum_agent((C, 'Dirty')))
    print(reflex_vacuum_agent((C, 'Clean')))

run()