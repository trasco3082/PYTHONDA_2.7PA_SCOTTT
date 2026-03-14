
'''
    Name: Tracey Scott
    Assignment: 2.7 PA 
    Creating program using Decision, Loop, Processing, Output Formatting

    Co-Pilot AI: https://copilot.microsoft.com/shares/Mg3xGqXWmpHYoYvEUcqDw  
'''
from datetime import datetime
studentName = input('Enter your studentName: ')
studentID = input('Enter your studentID: ')
print("Hello,", studentName)
print("Student ID;", studentID)
print("_" * 50)

correctNumber = 5
# user choice
print("The number from 1-10: ")
print("My choice number is")

# user tries
countTries = 0

# user guess
userChoice = 0

# while loop 1:
userChoice = 0
while userChoice != correctNumber:

    userChoice = int(input("Enter number between (1-10): "))
    countTries  = countTries + 1                       

    if userChoice >= 1 and userChoice <= 4:
        print("Your choice is too low.")
    elif userChoice >= 6 and userChoice <=10:
        print("Your choice is too high.")
    else:
        print("Your choice is correct.")

# The correct numberCoice and coutTries
print("You choice is correct;", correctNumber)
print("How many tries", countTries, "tries.")
print ("_" * 50)

#while loop 2
print("Output from the 'while loop:")
correctNumber = 5
counter = 0
while counter < 5:
    userChoice = userChoice + 1
    counter = counter + 1
    print("userNumber incremented by 1 is", userChoice)
print("_" * 50)

#For loop:
print("Output from the 'for' loop:")
userchoice = correctNumber
for i in range(5):
    userChoice = userChoice + 1
    print("userNumber incremented by 1 is", userChoice)

        
print("current date and time:", datetime.now())


      
