#general agent = workflow
#couunt temp = 20
#goal temp = 40
#make 3 function 
#precpet -> return  current temp
# process/chess action -> if current <goal->Higher
#else stop
#->act-> update curent temp if else or break
#run this in loop


current_temp = 20
goal_temp = 40

# 1. Percept function
def percept():
    return current_temp

# 2. Process / Choose action,.,.
def process(current, goal):
    if current < goal:
        return "HEAT_UP"
    else:
        return "STOP"

# 3. Act function
def act(action):
    global current_temp
    if action == "HEAT_UP":
        current_temp += 1   
    elif action == "STOP":
        return False        
    return True

# Main loop
while True:
    current = percept()
    action = process(current, goal_temp)
    
    if not act(action):
        break

print("Final Temperature:", current_temp)