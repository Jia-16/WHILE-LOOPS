totalChores = 4
originalCount = totalChores
print(f"You have {originalCount} chores to complete\n")

completedCount = 0
choreNum = 1

while choreNum <= totalChores:
    if choreNum == 1:
        nextChore = "Make your bed"
    elif choreNum == 2:
        nextChore = "Water the plants"
    elif choreNum == 3:
        nextChore = "Leave the bins for collection"
    else:
        nextChore = "Wash the dishes"
    
    answer = input(f"Have you done: {nextChore}? (yes/no)").lower().strip()

    if answer == "yes":
        completedCount += 1
        choreNum += 1
        print("Okay, we are making progress and being proactive. Good job")
    else:
        print("Are you kidding me? Please go and get it done and tell me if you have done it.")
    
    print("Chores remaining: ", totalChores - completedCount)
    print()

print("All done!")
print("yayyy! You finished all of your chores. I now allow you some screentime for your dedication.\n")

print("Now let's look at an infinite loop, you could get sucked into the loop forever if you are not careful")
testValue = 0
safetyCounter = 0
while testValue <= 0:
    print("This condition never changes, so it will keep repeating. Can get annoying tho.")
    safetyCounter += 1
    if safetyCounter == 3:
        print("We need to stop here, otherwise we wont be able to stop it from going out of control.")
    break

print("=====CHORE CHECKLIST=====")
print("Chores given: ", originalCount)
print("Chores completed: ", completedCount)
print("Chores left: ", totalChores - completedCount)
print("=========================")