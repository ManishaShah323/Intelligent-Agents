A = (0, 0)
B = (0, 1)

def reflex_vacuum_agent(percept):
    location, status = percept
    
    if status == 'Dirty':
        return 'Clean'
    elif location == A:
        return 'Right'
    elif location == B:
        return 'Left'

def run():
    print(reflex_vacuum_agent((A, 'Dirty')))
    print(reflex_vacuum_agent((A, 'Clean')))
    print(reflex_vacuum_agent((B, 'Dirty')))
    print(reflex_vacuum_agent((B, 'Clean')))

run()