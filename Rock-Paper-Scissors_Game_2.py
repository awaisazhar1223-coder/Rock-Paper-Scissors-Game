'''Project Rock Paper Scissors Game '''
'''
remember :

rock    = -1
paper   = 0
scissor = 1

'''
import random

# intro
print("-------------------------------------------------------------------------------------")
print(" ")
print("Welcome to Rock,Paper,Scissor Game 🎮")
print(" ")
print("press: |'r' for 'ROCK'| |'p' for 'PAPER'||'s' for 'SCISSORS'| or press: |'q' to Quit Game!| ")
print(" ")


# dictionaries :
dictionary = {"r":-1, "p":0, "s":1}
rev_dictionary = {-1:"Rock 🗿", 0:"Paper 📄", 1:"Scissors ✂️"}


# both scores are store here:
your_score = 0
computer_score = 0


# loop start here:
while True:

    print("-------------------------------------------------------------------------------------")
# value enter Here:
    yourstr = input("Enter Your Choice Here: ").lower()
    

# agar 'q' enter kia to exit ho jaye ga game se !    
    
    if yourstr == "q":
        print(" ") 
        print("Game is over !!")
        print("Current Dashboard : ⤵")
        print("Your score is     :",your_score)
        print("Computer score is   :",computer_score)
        print(" ")
        # shows whose has upper hand !
        if (your_score >computer_score):
           print("You has Upper-Hand Here So \n YOU WIN  (King)") 
        else:
           print("Computer has upper-hand here so \n YOU LOSE (Wasted)")
        print(" ")
        break


# agar enter kia hua word dict me nahi hay to 
    if yourstr not in dictionary:
        print("Invalid value or nothing is added ! ")    
        continue


# you and computer both get their values here: 
    you =  dictionary[yourstr]
    computer = random.choice([-1,0,1])


# display what you choice and what computer does!
    print(" ")
    print(f"Your Choice was  : {rev_dictionary[you]}")
    print(f"Computer Choices was : {rev_dictionary[computer]}")
    print(" ")


# Main event starts form here rock paper scissors portion:
    # Draw
    if (computer == you):
        print("It's a Draw ")
        your_score += 1
        computer_score += 1
        print(" ")
        print("Now Your Score is :",your_score)
        print("Now Comp Score is :",computer_score)
        
        print(" ")
        print("-------------------------------------------------------------------------------------")
          

    else:
        # Rock
         if (computer == -1 and you == 0):
           print("You Win !! ")
           your_score += 1
    
         elif(computer == -1 and you == 1):
           print("You Lose !! ")
           computer_score += 1
    
        # Paper
         elif (computer == 0 and you == 1):
            print("You Win !! ")
            your_score += 1
    
         elif(computer == 0 and you == -1):
            print("You Lose !! ")
            computer_score += 1
    
        # Scissors 
         elif (computer == 1 and you == -1):
            print("You Win !! ")
            your_score += 1
    
         elif(computer == 1 and you == 0):
            print("You Lose !! ")
            computer_score += 1
        
         else:
            print("Something Went Wrong !! ")


# score check kare ga ik bar play hone ke bad
         print(" ")
         print("Now Your Score is :",your_score)
         print("Now Comp Score is :",computer_score)
         print(" ")
         print("-------------------------------------------------------------------------------------")


# when we quit game it shows at the end !     
print("-------------------------------------------------------------------------------------")
print(" ")