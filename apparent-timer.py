import random

# The Apparent Timer is a timer that gets inaccurate over time
print("Welcome to the 'Apparent Timer', please tell us when you'd like to begin.")
start = input("Y/N? -> ")

if (input == "Y")
    actual_time = 0
    apparent_time = 0

    update_timer = 0
    event_timer = 0
    d20 = 0
    while() # main loop
        if (update_time <= 0)
            # random float count down for next update
            update_timer = random.uniform(0.0, 10.0)
        if (event_timer <= 0)
            # random float count down for next random event
            event_timer = random.uniform(10.0, 35.0)
            # random int (dice roll) for event selection
            d20 = random.randint(0, 19) + 1

        
else
    print("")
    print("Well, goodbye then...")
    input()
