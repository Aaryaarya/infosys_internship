# LOOP CONTROL STATEMENTS

# continue -> skip current iteration
for i in range(1, 6):
    if i == 3:
        continue    # skip printing 3
    print(i)

# break -> stop loop completely
for i in range(1, 6):
    if i == 4:
        break       # stop loop when i = 4
    print(i)

# pass -> do nothing, just placeholder
for i in range(1, 4):
    if i == 2:
        pass        # do nothing
    print(i)