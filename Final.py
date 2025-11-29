import graphics

'''''
INSTRUCTIONS:
Click on the window to start the game


To place an X or an O type a number from 1-9 
1 represents the top left and 9 is the bottem right etc..

Enter 0 to restart the game and click on the window to play again(after typing 0)

Enter 10 to save your current game

Enter 11 to load the game you saved

Enter 12 to close the game

Click on the window to restart if someone wins/a tie
'''

gameEnded=False
turn="X's"
spotChosen=""

#Points is a list of the points that an x or o can take
#This is a list of graphics.point objects
points=[]

#Points taken is a list that is initially all zeros
#it has 9 indexes that represents the 9 spots on the board
#A 0 represents an open spot, a 1 represents an o and a 2 represents an x
#This list is printed in the save file when the game is save and allows the saved game
#To be loaded
pointsTaken=[]

win = graphics.GraphWin()

#Creates the grid for the tic tac toe game
def createBoard():
    global points
    global pointsTaken
    global win


    l1= graphics.Line(graphics.Point(70,10),graphics.Point(70,190))
    l2= graphics.Line(graphics.Point(130,10),graphics.Point(130,190))
    l3= graphics.Line(graphics.Point(10,70),graphics.Point(190,70))
    l4= graphics.Line(graphics.Point(10,130),graphics.Point(190,130))


    l1.draw(win)
    l2.draw(win)
    l3.draw(win)
    l4.draw(win)

#These three variable are the x and y cords for the first middle and final spot
#In each row/column
#EX: Point (g1st,g1st) is the first point in the first row, (g1st,g2st) is the first point the middle row
    g1st=40
    g2nd=100
    g3rd=160

    p1= graphics.Point(g1st,g1st)
    p2= graphics.Point(g2nd,g1st)
    p3= graphics.Point(g3rd,g1st)
    p4=graphics.Point(g1st,g2nd)
    p5=graphics.Point(g2nd,g2nd)
    p6=graphics.Point(g3rd,g2nd)
    p7=graphics.Point(g1st,g3rd)
    p8=graphics.Point(g2nd,g3rd)
    p9=graphics.Point(g3rd,g3rd)





    points=[p1,p2,p3,p4,p5,p6,p7,p8,p9]
#This represents an empty board:
    pointsTaken=[0,0,0,0,0,0,0,0,0,0]

createBoard()


#Each x and o places on the board has its own object link to it
#This allows for easier access
class xo:

#Center is the cordinate point that the x or o will be drawn
#type is either x or o
#Number is the number reppresentation of the spot it is at (1-9)
    def __init__(self, center, type, number):
        self.center = center
        self.type = type
        self.number = number




    def getType(self):
         return self.type


    def getCenter(self):
        return self.center


#This function is necessary because an X is made of two different line objects
    def drawXO(self):

        global spotChosen
        global points
        global pointsTaken
        global win
        global xoObjectList
        if (self.type == "Circle"):
            l = graphics.Circle(self.center, 10)
            l.draw(win)
        #xoObjectList allows stores all x and o's drawn so they can be erased
            xoObjectList.append(l)
            self.l=l

            pointsTaken[self.number-1] = 1

        if(self.type == "X"):
            l1 = graphics.Line(graphics.Point(self.center.getX()-10,self.center.getY()-10),graphics.Point(self.center.getX()+10,self.center.getY()+10))
            l2 = graphics.Line(graphics.Point(self.center.getX() + 10, self.center.getY() - 10),graphics.Point(self.center.getX() - 10, self.center.getY() + 10))
            xoObjectList.append(l1)
            xoObjectList.append(l2)
            self.l1=l1
            self.l2=l2
            l1.draw(win)
            l2.draw(win)
            pointsTaken[self.number-1]=2

#Erases a specific x or o
    def eraseXO(self):
        if (self.type == "Circle"):
            self.l.undraw()
        else:
            self.l1.undraw()
            self.l2.undraw()




def CheckWinner(winner,wV):#wV stand for winner Value(x=2,O=1)
    global gameEnded
    global pointsTaken
    for r in range(1,9,3):
#Checks if their is a row of all the same type (x/O)
        if(pointsTaken[r-1]==wV and pointsTaken[(r+1)-1]==wV and pointsTaken[(r+2)-1]==wV):
            gameEnded=True
            print(winner,"Wins")
            return winner
    # Checks if their is a column of all the same type (x/O)
    for c in range(1,4):
        if (pointsTaken[c-1]==wV and pointsTaken[(c+3)-1]==wV and pointsTaken[(c+6)-1]==wV):
            gameEnded = True
            print(winner, "Wins")
            return winner

#Checks for diagonal wins
    if(pointsTaken[0]==wV and pointsTaken[4]==wV and pointsTaken[8] ==wV):
        gameEnded = True
        print(winner, "Wins")
        return winner
    if(pointsTaken[2]==wV and pointsTaken[4]==wV and pointsTaken[6] == wV):
        gameEnded = True
        print(winner, "Wins")
        return winner

    if(checkBoardFull()=="BoardFull"):
        print("Tie")
        gameEnded=True
    return "no"

#Checks if the board is full without a winner
def checkBoardFull():
    counter=0
    for i in pointsTaken:
        if i==0:
            return "none"
        else:
            counter+=1
        if counter==9:
            return"BoardFull"



#Sets up values for the start of the game
win.getMouse()
first=True
spotChosen=1
xoObjectList=[]


#Runs the game
def runGame():
    global gameEnded
    global turn
    global spotChosen
    global first

#Game ended becomes true if the player closes the game, restarts, or someone wins/ties
    while(gameEnded==False):



        spotChosen = eval(input("Which spot do you choose?(1-9) " + turn + " turn:"))
        if(spotChosen==0):
            gameEnded = True
            eraseAll()
            break

        first = False
        if (spotChosen <= 9 and spotChosen>0):
            if (turn == "X's"):

                if (pointsTaken[spotChosen-1] == 0):
                    #Creates an X object and draw it in the correct spot
                    a=xo(points[spotChosen - 1], "X", spotChosen)
                    a.drawXO()

                    CheckWinner("X's", 2)
                    turn = "Circle's"
                    first = True

                else:
                    #If the user enters a spot that is taken
                    print("This spot is taken")

            else:
                #Code for circles turn
                if (pointsTaken[spotChosen-1] == 0):
                    #Draws a circle in the correct spot
                    a=xo(points[spotChosen - 1], "Circle",spotChosen)
                    a.drawXO()

                    CheckWinner("Circle's", 1)
                    turn = "X's"
                    first = True

                else:
                        print("This spot is taken")
        else:
            #All extra user inputs (Not placing an x/o)
            if(spotChosen == 10):
                SaveGame()

            elif(spotChosen == 11):
                loadGame()

            elif(spotChosen == 12):
                gameEnded = True
                print("Closed")
                win.close()

            else:
                print("Enter a number between 1-9")

#Erases all none board drawings
def eraseAll():
    global xoObjectList
    for i in xoObjectList:
        i.undraw()

#Saves the game and prints by printing the pointsTaken list and the current turn
#in the Save text file
def SaveGame():
    global pointsTaken
    global turn
    save= open("Save.txt","w")

    print(pointsTaken,file=save)
    print(turn, file=save)
    print("Game Saved")
    save.close()

#Loads the game by drawing the correct objects based on the pointsTaken list
#Sets turn to the correct value
def loadGame():
    global pointsTaken
    global turn
    load = open("Save.txt","r")
    eraseAll()
    loadRead=load.readlines()
    loadRead[0]=(loadRead[0][1:len(loadRead[0])-2]).split(",")

    count=0
    load.close()
    print("Game Loaded")

    for i in loadRead[0]:

        if(int(i)==2):
            a = xo(points[count], "X", count+1)
            a.drawXO()
        elif(int(i)==1):
            a = xo(points[count], "Circle", count+1)
            a.drawXO()
        pointsTaken[count]=int(i)
        count=count+1

    turn=loadRead[1].strip()
    load.close()

runGame()


while(spotChosen!=12):
    win.getMouse()
    eraseAll()
    createBoard()
    gameEnded=False
    turn = "X's"
    runGame()













