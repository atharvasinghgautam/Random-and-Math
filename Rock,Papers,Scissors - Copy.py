import random
options=["Rock","Paper","Scissors"]
user_input=input("Choose your option Rock,Paper,Scissors: ")
computer_choice=random.choice(options)
print("User Input",user_input)
print("Computer choice",computer_choice)
if(user_input==computer_choice):
    print("It is a tie")
elif(user_input=="Rock" and computer_choice=="Scissors"):
    print("You win!")
elif(user_input=="Paper" and computer_choice=="Rock"):
    print("You win!")
elif(user_input=="Scissors" and computer_choice=="Paper"):
    print("You win!")
else:
    print("You Lose!")

