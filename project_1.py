import random                                                  #random module to generate a random for computer choice


cmd=0   
cmd=input("Press 1 to play the game: ")                      #variable that will initilase the game




while int(cmd)==1:                                           #loop to play the game again and again
    comp_choice=random.randint(-1,1)                        #computer choice generated
    try:
        user_choice_raw=input("Enter your choice by pressing s for snake, w for water, g for gun: ")        #user choice taken


        dict={                                              #dictionary to convert string user choice to comparable int choice
            "s":-1,
            "w":0,
            "g":1
        }

        rev_dict={                                           #reverse ditionary to convert int computer choice to printable user friendly string choice
            -1:"s",
            0:"w",
            1:"g"
        }


        user_choice=dict[user_choice_raw]                     #Conversion of user choice to comparable int choice
        comp_choice_raw=rev_dict[comp_choice]                 #Conversion of computer choice to printable user friendly string choice

        cs=comp_choice                                        #name shortend for easy code writing below
        us=user_choice

        print(f"Your choice is: {user_choice_raw}")           #displaying user their choice
        print(f"Your choice is: {comp_choice_raw}")           #displaying user computer choice
        
        
        if(us==cs):                                           # if else ladder condition to determine game result
            print("Game tie")
        elif(us==-1 and cs==0):
            print("You win")
        elif(us==-1 and cs==1):
            print("You lose")
        elif(us==0 and cs==1):
            print("You win")
        elif(us==0 and cs==-1):
            print("You lose")
        elif(us==1 and cs==-1):
            print("You win")
        elif(us==1 and cs==0):
            print("You lose")
        else:
            print("Invalid")

        cmd=0
        cmd=(input("Thank you for playing,press 1 to play again: "))

    except Exception as e:
        cmd=(input("Invalid choice,Press 1 to play again: "))

if(int(cmd)!=1):
    print("Invalid number entered")
    


