'''
DataArray = [0] * 100 #Array[1:100] OF INTEGER
def ReadFile():
    global DataArray
    try:
        file = open("IntegerData.txt" , 'r')
        for i in range(100):
            line = file.readline().strip()
            DataArray[i] = int(line)
    except IOError:
        print("File Not Found")

def FindValues():
    global DataArray
    count = 0 #Integer
    thisinput = int(input("Enter Search Term: "))
    if thisinput >=1 and thisinput<=100:
        for i in range(100):
            if DataArray[i] == thisinput:
                count+=1
    else:
        print("Value not relevant")
    return count


def BubbleSort():
    global DataArray
    Temp = 0 #Integer
    
    for x in range(99):
        for y in range(99-x):
            if DataArray[y] > DataArray[y+1]:
                Temp = DataArray[y]
                DataArray[y] = DataArray[y+1]
                DataArray[y+1] = Temp
#main
ReadFile()
print("Your value was found " + str(FindValues()) + " times" )
BubbleSort()
print(DataArray)
'''

Number = 1 #Integer
Colour = "" #String

class Card:
    def __init__(self, number, colour):
        self.__Number = number
        self.__Colour = colour
    def GetNumber(self):
        return self.__Number
    def GetColour(self):
        return self.__Colour

Red1 = Card(number= 1, colour= "Red")
Red2 = Card(number= 2, colour = "Red")
Red3 = Card(number= 3, colour = "Red")
Red4 = Card(number= 4, colour= "Red")
Red5 = Card(number= 5, colour = "Red")
Yel1 = Card(number= 1, colour = "Yellow")
Yel2 = Card(number= 2, colour = "Yellow")
Yel3 = Card(number= 3, colour = "Yellow")
Yel4 = Card(number= 4, colour= "Yellow")
Yel5 = Card(number= 5, colour = "Yellow")
Blu1 = Card(number= 1, colour = "Blue")
Blu2 = Card(number= 2, colour = "Blue")
Blu3 = Card(number= 3, colour = "Blue")
Blu4 = Card(number= 4, colour= "Blue")
Blu5 = Card(number= 5, colour = "Blue")

class Hand(Card):
    def __init__(self, Card1, Card2, Card3, Card4, Card5):
        self.Cards = []
        self.FirstCard = 0
        self.NumberCards = 5
        self.Cards.append(Card1)
        self.Cards.append(Card2)
        self.Cards.append(Card3)
        self.Cards.append(Card4)
        self.Cards.append(Card5)

    def GetCard(self, index):
        return self.Cards[index]

Player1 = Hand(Red1,Red2, Red3, Red4, Yel1)
Player2 = Hand(Yel2, Yel3, Yel4, Yel5, Blu1)

def CalculateValue(thisHand):
    score =0
    for i in range(5):
        if(thisHand.Cards[i].GetColour() == "Red"):
            score +=5
        elif(thisHand.Cards[i].GetColour() == "Yellow"):
            score += 15
        elif(thisHand.Cards[i].GetColour() == "Blue"):
            score +=10
    return score

if CalculateValue(Player1) > CalculateValue(Player2):
    print(f"player1 wins, score: {CalculateValue(Player1)}") 
elif CalculateValue(Player1) < CalculateValue(Player2):
    print(f"player2 wins, score: {CalculateValue(Player2)}")
else:
    print(f"Draw {CalculateValue(Player1)}") 