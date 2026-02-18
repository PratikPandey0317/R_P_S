import random
l=["Rock","Paper","Scissors"]
''' 
rock vs paper = paper wins
rock vs scissors = rock wins
paper vs scissors = scissors wins

'''
while True:
    user_counter=0
    computer_counter=0
    user_choice=int(input('''Game Started........
                          1 yes
                          2 no | exit
                          
                          '''
                          ))
    if user_choice==1:
        for a in range(1,6):
            user_input=int(input('''Enter your choice
                                1 rock
                                2 paper
                                3 scissors
                                
                                '''
                                ))
            if user_input==1:
                user_choice_name="Rock"
            elif user_input==2:
                user_choice_name="Paper"
            elif user_input==3:
                user_choice_name="Scissors"
            else:
                print("Invalid input")
                continue
            computer_choice=random.choice(l)
            print(f"User choice is {user_choice_name}")
            print(f"Computer choice is {computer_choice}")
            if user_choice_name==computer_choice:
                print("It's a tie")
            elif user_choice_name=="Rock" and computer_choice=="Paper":
                print("Computer wins")
                computer_counter+=1
            elif user_choice_name=="Rock" and computer_choice=="Scissors":
                print("User wins")
                user_counter+=1
            elif user_choice_name=="Paper" and computer_choice=="Rock":
                print("User wins")
                user_counter+=1
            elif user_choice_name=="Paper" and computer_choice=="Scissors":
                print("Computer wins")
                computer_counter+=1
            elif user_choice_name=="Scissors" and computer_choice=="Rock":
                print("Computer wins")
                computer_counter+=1
            elif user_choice_name=="Scissors" and computer_choice=="Paper":
                print("User wins")
                user_counter+=1
        print(f"User score is {user_counter}")
        print(f"Computer score is {computer_counter}")
        if user_counter>computer_counter:
            print("User wins the game")
        elif user_counter<computer_counter:
            print("Computer wins the game")
        else:
            print("It's a tie") 
            
    elif user_choice==2:
        print("Game exited")
        break
            
    else:
        print("Invalid input")
        continue
       
           
    