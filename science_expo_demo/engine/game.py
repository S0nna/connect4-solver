from engine.turnHandler import playerTurn, botTurn

game = True
bot_on = True

user_choice = ""

def request_bot(): 
    user_choice = input("Would you like to play versus a bot? (y/n) ")

request_bot()

if user_choice == "y":
    bot_on = True
else:
    bot_on = True


if bot_on == True:
    while game:
        playerTurn()
        botTurn()
else:
    while game:
        playerTurn()