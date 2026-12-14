totalHw = 4
originalCount = totalHw
print(f"You have {originalCount} homework tasks to complete\n")

completedCount = 0
hwNum = 1

while hwNum <= totalHw:
    if hwNum == 1:
        nextHw = "Algebra sheet"
    elif hwNum == 2:
        nextHw = "Study of fossil formation"
    elif hwNum == 3:
        nextHw = "Poem essay"
    else:
        nextHw = "Civic action"
    
    answer = input(f"Have you done: {nextHw}? (yes/no)")

    if answer == "yes":
        completedCount += 1
        hwNum += 1
        print("Okay, we are making progress and being responsible of our procrastination. Well done!")
    else:
        print("Are you kidding me? Please go and get it done and tell me if you have done it.")
    
    print("Chores remaining: ", totalHw - completedCount)
    print()

print("All done!")
print("yayyy! You finished all of your homework. You can rest for a bit, you deserve it after all the brain power you needed to finish the homeowrk in time.\n")

print("Now let's look at an infinite loop, you could get sucked into the loop forever if you are not careful")
testValue = 0
safetyCounter = 0
while testValue <= 0:
    print("This condition never changes, so it will keep repeating. Can get annoying tho.")
    safetyCounter += 1
    if safetyCounter == 3:
        print("We need to stop here, otherwise we wont be able to stop it from going out of control.")
    break

print("=====HOMEWORK CHECKLIST=====")
print("Homework handed: ", originalCount)
print("Homework completed: ", completedCount)
print("Homework left: ", totalHw - completedCount)
print("=========================")