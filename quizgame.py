ans = input("Would you like to pay the quiz game?")

if ans.lower() != "yes":
    quit()
print("Ok lets get you started")

question1 = input("What is the capital of france? ")
if question1.lower() == "paris":
    print("Yesss onto the next round")
else:
    print("OOPS")
question1 = input("What is the capital of germany? ")
if question1.lower() == "berlin":
    print("Yesss onto the next round")
else:
    print("OOPS")


