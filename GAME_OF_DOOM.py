#Simple text-based game that allows the player to choose their own path and make decisions 
# that affect the outcome of the game.
#Although the game is a meme and theres only one way to win so it takes trial and error.

name = input("Type your player name: ").strip().title()  # Ask user for their name, remove whitespace, and capitalize it
print("Welcome to the game of DOOM " + name + ", Prepare to be tarnished!") #using satring concatination to print the name of the player in the welcome message
#Printing String Variable to screen to startb the inital proccess of code


Ready_play = input("Are you ready to play? ").strip().lower() #Remove white space and even if response is capped it will be put into lowercase.
if Ready_play == "yes" or Ready_play == "y":
    print("Great! You decide to proceed and you get access to a weapon of choice.")

else:
    quit("If you are not ready to play, then I guess you will die in the game. Goodbye!")

weapon_choice = input("Do you decide to choose a sword, a greatsword, or a basketball? ").strip().lower()
if weapon_choice == "sword" or weapon_choice == "greatsword":
      print("I see you've chosen the " + weapon_choice + ". NOW GET A MOVE ON!")
      
elif weapon_choice == "basketball":
      print("...Not sure why you would choose a basketball...but I guess it could come in handy. Just proceed.")
      print("*The narrator sighs*")
  
else:
      quit("If you can't make a decision, then I'LL KILL YOU MYSELF!")
  
print("You have 3 directions to choose from: left, right, or straight.")
direction_choice = input("Which direction do you choose? ").strip().lower()
      #PLAYER CHOOSES WHICH DIRECTION TO GO AND THE GAME WILL RESPOND ACCORDINGLY. ALL OUTCOMESD ARE DIFFERENT,
      #BUT ALL LEAD TO THE FINAL BOSS.
if direction_choice == "left": #All options the player can make becaudse they decided to go left. The player will encounter a beast monster and must fight it.
    print("You have chosen to go left. You encounter a beast monster and you must fight it!")
    print("The monster quick on it's feet decides to swing!")
    fight_choice = input("Do you dodge or block? ").strip().lower()
    if fight_choice == "dodge":
        print("You successfully dodged the monster's attack and now its your turn to make a choice!")
        choice = input("Do you want to attack or run away? ").strip().lower()
        if choice == "attack" and weapon_choice == "sword":
            print("You swing your sword with rapid attacks and until the beast monster bleeds out and you drink the blood of your dying prey.")
            print("defeating the beast monster levels up your strength and agility stats but you've been posioned and slowly fade away.")
            quit("Narrator: Not sure why you'd do that but congrats on at least not dying early?")

        elif choice == "attack" and weapon_choice == "greatsword":
            print("You swing your greatsword with a powerful attack and the beast monster is split in two but its blood gets into your mouth.")
            print("defeating the beast monster levels up your strength and agility stats but you've been posioned and slowly fade away.")
            quit("Narrator: I am impressed but you are definitley a loser.")

        elif choice == "attack" and weapon_choice == "basketball":
            print("You throw the basketball at the beast monster and it bounces off its head, and you gte mauled to death.....")
            quit("Narrorator: Still not sure why you decided to choose a basketball, but I guess it was your choice. Game over.")

        elif choice == "run away":
            print("You run away from the beast monster and it chases you down and mauls you to death.")
            quit("Narrator: You should have stayed and fought. Game over.")

        else:
            print("You hesitated and died instantly.")
            quit("Narrator: Maybe next time you should have not hesitated.")

        if fight_choice == "block":
            if fight_choice == "block" and weapon_choice == "sword":
                print("You somewhat block the monster's attack and counter with a swift attack and kill the beast monster.")
                print("defeating the beast monster levels up your strength and agility stats but you've been posioned and slowly fade away.")
            elif fight_choice == "block" and weapon_choice == "greatsword":
                print("You somewhat block the monster's attack and counter with a powerful attack and kill the beast monster in one swing.")
                print("defeating the beast monster levels up your strength and agility stats but you've been posioned and slowly fade away.")
            elif fight_choice == "block" and weapon_choice == "basketball":
                print("You hold the basketball up ready to block then the beast monster attack cuts through the basketball and mauls you to death.")
                quit("Narrator: I mean...WHat did you think was going to happen? You're dead AF -_-.")

        else:
              print()
              quit("Narrator: Dude did you even try? You're not the main character. You just got mauled to death.")
        

elif direction_choice == "right": #All options the player can make because they decided to go right. The player will encounter a wise old man and must interact with him.
        print("You have chosen to go right. You encounter a wise old man and he asks you a question.")
        print("The wise old man asks you: 'What is the meaning of life?'")
        answer = input("What is your answer? ").strip().lower()
        if answer == "23" or answer == "lebron" or answer == "twenty three" or answer == "Lebron" or answer == "LEBRON" or answer == "Lebron James" or answer == "lebron james":
            print("The wise old man nods approvingly and gives you a secret treasure!")
            print("You obtain a phone with only one number in it? Confused as of why you'd need it, you have a feeling you're ready to face the final boss.")
            print("You proceed to encounter the final boss...THE GREAT RADAHN! Without a second thouht with his masive gravity bending swords, Radahn launches 2 massives boulders at you and you must dodge or block!")
            fight_choice = input("Do you dodge, block, or use the phone? ").strip().lower()
            if fight_choice == "dodge":
                print("You're too slow and the boulders hit you and you die instantly.")
                quit("Narrator: Maybe next time you won't stumble into the final boss first.")

            elif fight_choice == "block":
                if fight_choice == "block" and weapon_choice == "sword":
                    print("You instantly get hit by the boulders as the sword breaks on contact and die instantly.")
                    quit("Narrator: Maybe try a different weapon next time?")

                elif fight_choice == "block" and weapon_choice == "greatsword":
                    print("you attempt to block the boulders with your sturdy greatsword but the boulders are too heavy and you die instantly.")
                    quit("Narrator: Maybe try leveling up next time?")

                elif fight_choice == "block" and weapon_choice == "basketball":
                     print("You attempt to block the boulders with your basketball but the boulders kill you instantly.")
                     quit("Narrator: I mean...This obviously wasn't the best choice of weapon. Maybe next time you should choose a better weapon.")

            elif fight_choice == "use the phone" and weapon_choice == "basketball":
                print("You use the phone and call the number. The person on the other end is none other than Lebron James himself!")
                print("Lebron James appears in a flash of light and uses his superhuman strength to destroy Radahn with a single punch.")
                quit("I cannot believe you survived with a basketball and Lebron James saved you...You won so That's it I guess.")

            elif fight_choice == "use the phone" and weapon_choice == "sword" or weapon_choice == "greatsword":
                print("You use the phone and call the number.....No one answers. You are left to fight Radahn alone and he kills you instantly.")
                quit("Narrator: Maybe next time you should have chosen a better weapon or not used the phone.")

            else:    
                print("you hesitated and died instantly.")
                quit("Narrator: Maybe next time you should have not hesitated.")
        
        else: #Same direction but different outcome due to wrong answer
            print("The wise old man shakes his head and disappears into the shadows.")
            print("Nothing happens and you have no other choice then to proceed to the final boss.")
            print("You encounter the final boss...THE GREAT RADAHN! Without a second thouht with his masive gravity bending swords, Radahn launches 2 massives boulders at you and you must dodge or block!")
            fight_choice = input("Do you dodge or block? ").strip().lower()
            if fight_choice == "dodge":
                print("You're too slow and the boulders hit you and you die instantly.")
                quit("Narrator: Maybe next time you won't stumble into the final boss first.")

            elif fight_choice == "block":
                if fight_choice == "block" and weapon_choice == "sword":
                    print("You instantly get hit by the boulders as the sword breaks on contact and die instantly.")
                    quit("Narrator: Maybe try a different weapon next time?")

                elif fight_choice == "block" and weapon_choice == "greatsword":
                    print("you attempt to block the boulders with your sturdy greatsword but the boulders are too heavy and you die instantly.")
                    quit("Narrator: Maybe try leveling up next time?")

                elif fight_choice == "block" and weapon_choice == "basketball":
                    print("You attempt to block the boulders with your basketball but the boulders kill you instantly.")
                    quit("Narrator: I mean...This obviously wasn't the best choice of weapon. Maybe next time you should choose a better weapon.")

                else:    
                    print("you hesitated and died instantly.")
                    quit("Narrator: Maybe next time you should have not hesitated.")

elif direction_choice == "straight": #All options the player can make because they decided to go straight ahead. The player actually head straight to the boss.
        print("You have chosen to go straight. You encounter the final boss and must fight it!")
        print("The final boss is the great Radahn! Without a second thouht with his masive gravity bending swords, Radahn launches 2 massives boulders at you and you must dodge or block!")
        fight_choice = input("Do you dodge or block? ").strip().lower()
        if fight_choice == "dodge":
               print("You're too slow and the boulders hit you and you die instantly.")
               quit("Narrator: Maybe next time you won't stumble into the final boss first.")

        elif fight_choice == "block":
            if fight_choice == "block" and weapon_choice == "sword":
                print("You instantly get hit by the boulders as the sword breaks on contact and die instantly.")
                quit("Narrator: Maybe try a different weapon next time?")

            elif fight_choice == "block" and weapon_choice == "greatsword":
                print("you attempt to block the boulders with your sturdy greatsword but the boulders are too heavy and you die instantly.")
                quit("Narrator: Maybe try leveling up next time?")

            elif fight_choice == "block" and weapon_choice == "basketball":
                print("You attempt to block the boulders with your basketball but the boulders kill you instantly.")
                quit("Narrator: I mean...This obviously wasn't the best choice of weapon. Maybe next time you should choose a better weapon.")

            else:
                print("you hesitated and died instantly.")
                quit("Narrator: Maybe next time you should have not hesitated.")
                