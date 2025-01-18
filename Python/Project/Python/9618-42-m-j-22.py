class Card:
    number = 0
    Colour = ""
    def __init__(self, Num, Col):
        self.__number = Num
        self.__Colour = Col
    def GetNumber(self):
        return self.number
    def GetColour(self):
        return self.Colour

CardArray = [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0] #integer
try:
    Filename = "CardValues.txt"
    File = open(Filename,'r')
    for x in range(0,30):
        NumberRead = int(File.readline())
        ColourRead = File.readline()
        CardArray[x] = Card(NumberRead, ColourRead)
    File.close
except IOError:
    print("Could not find file") 

print(CardArray)