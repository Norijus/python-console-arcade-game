#Imports
import time
import os
import random
import csv
import msvcrt

#Var

os.chdir(os.path.dirname(os.path.abspath(__file__))) #Uses the same directory as the code is for the csv file. Therefore i dont need to have to have a specific path if someones else plays the game.

#Variables for the player.
playerHealth = 100 #Base players health.
xPosPlayer = random.randrange(0,20) #Players x-cords
yPosPlayer = random.randrange(0,20) #Players y-cords
goalReached = False #Boolean for when player reaches the goal.

#These are the object symbols.
playerSymbol = "\033[0;36mP\033[0;0m"
gridSymbol = "❑"
endSymbol = "\033[33mX\033[0;0m"
enemySymbol = "E"
wallSymbol = "\033[35m☒\033[0;0m"

#These are the programs loop booleans.
isGameRunning = True #Loop for the game.
mainMenuRunning = True #Loop for the main menu.
movementbool = False #Loop for the movement.

#Counters for one time for loops to run.
mainMenuCounter = 0
gameCounter = 0

saveScoreBool = False #Boolean to decide if to save score or not.
score = 0 #The score.

#Variables for the map.
rows = 20 #For the gridMap array.
cols = 20 #For the gridMap array.
gridMap = [[gridSymbol for y in range(cols)] for x in range(rows)] #The array of the map.
levelDiff = 5 #Level difficulty for the current game.
wallAmmount = 20 #How many walls in the map base is 20.
levelNum = 1

class Color(): #Class to change color of things. Ex (\033) is the ACSII color code: (\033[ColorCode;BackgroundColor;FontChanges]).

    cyan = '\033[0;36m'
    off = '\033[0;0m'
    bold = "\033[1m"
    red = "\033[1;31m"
    orange = "\033[33m"
    yellow = "\033[33m"
    green = "\033[32m"
    blue = "\033[34m"
    violet = "\033[35m"
    underline = "\033[4m"
    white = "\033[0;37m"

    #Background color + colored text
    whiteBlack = "\033[30;47m"

class Player(): #Class for the player object. Allows setting variables like health and x and y cords without much hassle.

    def __init__(self, xPosition, yPosition): #Class constructor sets the values needed for the class.

        self._x = xPosition
        self._y = yPosition
        self._health = 100

    #Getters.
    def get_x(self):
        return self._x

    def get_y(self):
        return self._y

    def get_health(self):
        return self._health
    
    def get_score(self):
        return self._score

    #Setters.
    def set_health(self, value):
        self._health = value

    def set_x(self, value):
        self._x = value
    
    def set_y(self, value):
        self._y = value

    #class functions.
    def collision(): #Checks the collisions between the player and enemy.

        xcords = player.get_x()
        ycords = player.get_y()
        Health = player.get_health()         

        if (gridMap[ycords][xcords] == Color.red + enemySymbol + Color.off): #Checks players (x,y) on the grid to check if its going to collide with an enemy.

            Health -= 15
            player.set_health(Health) #Sets the health to the class when it hits an enemy.

            if (Health < 0): #Checks if the health is > 0 which it then sets the health to 0.

                Health = 0
                player.set_health(Health) 

        else:

            Health -= random.randrange(1,5)
            player.set_health(Health) #If the player doesnt collide with a enemy it takes a random value (1-5) away from the health.

            if (Health < 0):

                Health = 0
                player.set_health(Health)

def printMainMenu(): #Prints the main menu out on to terminal.

    gameText = Color.red + "W" + Color.off + Color.blue + "e" + Color.off + Color.cyan + "l" + Color.off + Color.green + "c" + Color.off + Color.violet + "o" + Color.off + Color.orange + "m" + Color.off + Color.yellow + "e" + Color.off
    print("\n                 ╔══════════════════════════════════════════════════════════════════════════════════╗\n\n\n" + "                                                       " + gameText +"\n                                                          To"  +"\n                                                       "+ Color.underline + "My Game!"+ Color.off+"\n\n"+ Color.red +"                                                                             Highest Score: " + Color.off + highestScore() +"\n" + "                 ╚══════════════════════════════════════════════════════════════════════════════════╝")
    print("                                          "+ Color.whiteBlack +  "Type The Option You Want To Pick!" + Color.off)
    print("                                          1: Start\n                                          2: Set difficulty ( Current Difficulty: "+ str(levelDiff) +" )"+"\n                                          3: Exit")
                
def printDeathScreen(): #Prints out the death screen.
    
   print("\n                 ╔══════════════════════════════════════════════════════════════════════════════════╗\n\n\n"+"                                                   "+"\n                                                      "+ Color.red + "You Died!" + Color.off  +"\n\n\n"+"                 ╚══════════════════════════════════════════════════════════════════════════════════╝")

def printGoalScreen(): #Prints out the goal screen.
       print("\n                 ╔══════════════════════════════════════════════════════════════════════════════════╗\n\n\n"+"                                                   "+"\n                            "+ Color.yellow + "Well done You reached the goal. Difficulty has increased!" + Color.off  +"\n\n\n"+"                 ╚══════════════════════════════════════════════════════════════════════════════════╝")

def addAndSaveScore(saveScore, playerScore): #This function either adds or saves score.
        
    score = playerScore

    if (saveScore == True):

        with open("score.csv", "r") as f:

            savedScore = int(f.readline()) #Opens a read-only csv file to read the score from it and put it in a variable. 

        if (savedScore < score): #Checks if the current score is bigger than the saved score in the csv file.

            with open("score.csv", "w") as f:

                f.writelines(str(score)) #Opens a write-only csv file to overwrite the score.

    elif(saveScore == False):

        score += random.randint(1,10)

        return score #Returns the score after it has added a number (1-10) to the score.        
        
def checkEndGoal(): #This checks if the player is at the goal symbol.

    if (gridMap[player.get_y()][player.get_x()] == endSymbol):

        return True
    
    else:

        return False

def printGrid(): #Prints the grid by printing out the grid from a list.

    print ("")
    healthTxt = str(player.get_health())
    level = str(levelNum)

    for y in range(20):

        for x in range(20):

            print(gridMap[y][x], end = "    ")

            continue
        
        print ("\n")
    print("━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━⊱⋆ "+ Color.red + "Health: " + f"{healthTxt:0>3}" + Color.off +" ⋆⊰━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━")
    print("Level: "+f"{level:0>3}"+"      ⋆⊰━━━━━━━━━━━━━━━━━━━━━━⊱⋆ "+ Color.green + "Score: " + f"{score:0>3}" + Color.off +"  ⋆⊰━━━━━━━━━━━━━━━━━━━━━━⊱⋆      Level: " + f"{level:0>3}")

def resetMap(gridMap): #Resets the map when the player either dies or has reached the goal symbol.

    map = gridMap
    map = [[gridSymbol for y in range(cols)] for x in range(rows)] #This resets the map to all grid symbols.

    return map

def insertToMap (levelDiff, player1): #Inserts enemies, player and end goal to the map.

    player1 = player1

    for i in range(wallAmmount):
        wallX = random.randint(0,19)
        wallY = random.randint(0,19)

        gridMap[wallY][wallX] = wallSymbol

    for i in range(levelDiff):

        enemyX = random.randrange(0,20)
        enemyY = random.randrange(0,20)
        gridMap[enemyY][enemyX] = Color.red + enemySymbol + Color.off #Inserts the enemys into the map depending on what the level difficulty is.                
  
    gridMap[yPosPlayer][xPosPlayer] = playerSymbol
    player1.set_x(xPosPlayer)
    player1.set_y(yPosPlayer) #Sets the (x,y) cords of the player and adds the player to the map.

    endPointY = random.randrange(0,20)
    endPointX = random.randrange(0,20)

    gridMap[endPointY][endPointX] = endSymbol #Sets the (x,y) cords of the goal and adds it to the map.

def checkEndPoint(): #This checks after the endGoal has been added if it is still on the map and not been overwritten by any other objects.

    if endSymbol in gridMap: #Checks if the end symbol exists in the list. If true then it will pass if its false it will add the endpoint back in.

        pass

    else:

        endPointY = random.randrange(0,20)
        endPointX = random.randrange(0,20)

        gridMap[endPointY][endPointX] = endSymbol

def highestScore(): #This reads the highest score that has been saved in a csv file and returns the number.

    with open("score.csv", "r") as f:

        highScore = str(f.readline())

    return highScore #Reads the csv file only to allow the highest score to be shown on the main menu.
   
while(isGameRunning): #Main game loop.

    while (mainMenuRunning == True): #The main menu loop.
                    
        if(mainMenuCounter == 0): #A single iteration to print out the main menu.

            printMainMenu()
            mainMenuCounter = mainMenuCounter + 1

        time.sleep(1)
        userInput = str(input()) #User inputs for options: 1, 2, 3.

        if (userInput == "1"): #Option: 1 Starts the game up.

            print("Enjoy the game!")
            time.sleep(3)
            os.system("cls")
            mainMenuRunning = False

        elif (userInput == "2"): #Option: 2 Allows the user to enter a difficulty which spawns more enemies on the map. 

            userOption2 = True

            while (userOption2 == True):

                print("Choose a difficulty from 3 to 12.")

                try:

                    userDifficulty = int(input()) #Validating the difficulty.

                    if (userDifficulty >= 3 and userDifficulty <= 12):

                        userOption2 = False
                        print("Your chosen difficulty is " + str(userDifficulty) + " (Please wait a moment!)") #Validates the user input.
                        levelDiff = userDifficulty   #Sets the level difficulty the user entered.                
                        time.sleep(3)
                        os.system("cls")
                        printMainMenu() #Updates the main menu.
                        if (levelDiff > 8):
                            wallAmmount = 40
                        else:
                            wallAmmount = 20

                    else:

                        print("Please choose a difficulty from 3 to 12!"+ " (Please wait a moment!)")
                        userOption2 == True
                        time.sleep(2)
                        os.system("cls")
                        printMainMenu() #This code prompts the user to enter a suitable number.

                except:

                    print("Please write a number hahaha. (Please wait a moment!)")
                    time.sleep(3)
                    os.system("cls")
                    printMainMenu()
                    userOption2 = True #Catches any non-number value to prompt the user to enter a numerical value.

        elif (userInput == "3"): #Option: 3 Will close the application.

            quit()
        else:

            print("Please choose a suitable option :)")
            time.sleep(3)
            os.system("cls")
            printMainMenu() #Prompts the user to make sure it chooses an option between (1-3).
    
    if (gameCounter == 0):

        player = Player(0,0)
        insertToMap(levelDiff, player)
        os.system("cls")
        printGrid()
        gameCounter = gameCounter + 1 #This code initialises the game variables and it only runs once.
        checkEndGoal()

    try:   
        
        if  (movementbool == False): #This loop stops all input from the user when the game has ended.                                                                                                                              
            
            movement = msvcrt.getwch()
            time.sleep(0.1)

            if (movement == "w" and player.get_y() > 0 and gridMap[player.get_y() - 1][player.get_x()] != wallSymbol): #Checks what direction the player is moving.

                yPosPlayer -= 1
                player.set_y(yPosPlayer)
                if (checkEndGoal() == True):                    
                    goalReached = True
                    addAndSaveScore(goalReached, score)
                Player.collision()
                gridMap[player.get_y()][player.get_x()] = playerSymbol #Adds the players cords to the grid.
                gridMap[player.get_y() + 1][player.get_x()] = gridSymbol #Makes sure the players previous square gets filled in with a box. 
                score = addAndSaveScore(saveScoreBool,score) 

            elif (movement == "s" and player.get_y() < 19 and gridMap[player.get_y() + 1][player.get_x()] != wallSymbol):

                yPosPlayer += 1
                player.set_y(yPosPlayer)
                if (checkEndGoal() == True):
                    goalReached = True
                    addAndSaveScore(goalReached, score)
                Player.collision()
                gridMap[player.get_y()][player.get_x()] = playerSymbol
                gridMap[player.get_y() - 1][player.get_x()] = gridSymbol
                score = addAndSaveScore(saveScoreBool,score)

            elif (movement == "a" and player.get_x() > 0 and gridMap[player.get_y()][player.get_x() - 1] != wallSymbol):

                xPosPlayer -= 1
                player.set_x(xPosPlayer)
                if (checkEndGoal() == True):
                    goalReached = True
                    addAndSaveScore(goalReached, score)
                Player.collision()
                gridMap[player.get_y()][player.get_x()] = playerSymbol
                gridMap[player.get_y()][player.get_x() + 1] = gridSymbol
                score = addAndSaveScore(saveScoreBool,score)

            elif (movement == "d" and player.get_x() < 19 and gridMap[player.get_y()][player.get_x() + 1] != wallSymbol):

                xPosPlayer += 1
                player.set_x(xPosPlayer)
                if (checkEndGoal() == True):
                    goalReached = True
                    addAndSaveScore(goalReached, score)                
                Player.collision()
                gridMap[player.get_y()][player.get_x()] = playerSymbol
                gridMap[player.get_y()][player.get_x() - 1] = gridSymbol
                score = addAndSaveScore(saveScoreBool,score)
                
            os.system("cls")
            printGrid()

            if (player.get_health() == 0 ): #A loop which checks if the player health is below or equal to 0. Then it will stop the game loop and restart the game.  

                time.sleep(1)                        
                os.system("cls")
                printDeathScreen()
                time.sleep(3)
                os.system("cls")
                mainMenuRunning = True
                gameCounter = 0
                mainMenuCounter = 0
                gridMap = resetMap(gridMap)
                levelDiff = 5
                score = 0
            
            if (goalReached == True): #A loop to check if the player has reached the end and then restarts the game with an increased difficulty.

                os.system("cls")
                printGoalScreen()
                time.sleep(3)
                os.system("cls") 
                gameCounter = 0
                mainMenuCounter = 0
                gridMap = resetMap(gridMap)
                levelDiff = levelDiff + 1
                goalReached = False
                wallAmmount = wallAmmount + 2
                levelNum += 1            
    except: #Catches errors if the user inputs a wrong key. Which then breaks the loop and waits for another key press from the user.
        break

#If any errors happen it will prompt the user to restart the game.
print("Error has occured please restart game.")
time.sleep(3)
quit()