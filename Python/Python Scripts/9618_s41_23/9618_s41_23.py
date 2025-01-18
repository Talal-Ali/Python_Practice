'''


#main
DataArray = [0]*25 #ARRAY OF INTEGER
file = open("Data.txt", 'r')

for i in range(25): #i:INTEGER
    line = file.readline().strip() #String
    DataArray[i] = line
def PrintArray(x): #PrintArray():PROCEDURE , x:ARRAY[1:25] OF INTEGER

    string = "" #String
    for y in range(25):
        string = string + " " + x[y]
    print(string)


def LinearSearch(search): #LinearSearch(): FUNCTION, search: INTEGER
    global DataArray
    count = 0 #Integer
    for i in range(25):
        if int(DataArray[i]) == int(search):
            count = count + 1
    return count

#main
inp = int(input("Enter your search term: ")) #inp: INTEGER
while(inp < 0 or inp >100):
    inp = int(input("Search term should be between 0 and 100 inclusive: "))
PrintArray(DataArray)
temp = LinearSearch(inp) #temp: INTEGER
print("The number " , inp , " is found " , temp ,"times.")
'''
class Vehicle(): #Vehicle: CLASS
    id = "" #id: STRING
    maxspeed = 0 #maxspeed: INTEGER
    currentspeed = 0 #currentpeed: INTEGER
    increaseamount = 0 #increaseamount: INTEGER
    horizontalposition = 0 #horizontalposition: INTEGER

    def __init__(self, ID, MaxSpeed, IncrAmount):
        self.__id = ID
        self.__maxspeed = MaxSpeed
        self.__currentspeed = 0
        self.__increaseamount = IncrAmount
        self.__horizontalposition = 0

    def GetCurrentSpeed(self):
        return self.__currentspeed
    def GetIncreaseAmount(self):
        return self.__increaseamount
    def GetHorizontalPosition(self):
        return self.__horizontalposition
    def GetMaxSpeed(self):
        return self.__maxspeed

    def SetCurrentSpeed(self, speedval): #speedval: INTEGER
        self.__currentspeed = speedval
    def SetHorizontalPosition(self, horival): #horival: INTEGER
        self.__horizontalposition = horival

    def IncreaseSpeed(self):
        if self.__currentspeed <= self.__maxspeed:
            self.__currentspeed += self.__increaseamount
            self.__horizontalposition += self.__currentspeed

class Helicopter(Vehicle):
    VerticalPosition = 0 #VerticalPosition: INTEGER
    VerticalChange = 0 #VerticalChange: INTEGER
    MaxHeight = 0 #MaxHeight: INTEGER

    def __init__(self, IDh, MaxSpeedh, IncrAmounth, vertchange, maxheight):
        Vehicle.__init__(self, IDh, MaxSpeedh, IncrAmounth)
        self.__VerticalPosition = 0
        self.__VerticalChange = vertchange
        self.__MaxHeight = maxheight

    def IncreaseSpeed(self):
        def IncreaseSpeed(self):
            self.__VerticalPosition = self.__VerticalPosition + self.__VerticalChange
            if (self.__VerticalPosition > self.__MaxHeight):
                self.__VerticalPosition = MaxHeight
            Vehicle.SetCurrentSpeed(self, Vehicle.GetCurrentSpeed(self) +
                                    Vehicle.GetIncreaseAmount(self))
            if (Vehicle.GetCurrentSpeed(self) > Vehicle.GetMaxSpeed(self)):
                Vehicle.SetCurrentSpeed(self, Vehicle.GetMaxSpeed(self));
            Vehicle.SetHorizontalPosition(self, Vehicle.GetHorizontalPosition(self) +
                                          Vehicle.GetCurrentSpeed(self))

    def OutputInfo(self):  # OutputInfo: PROCEDURE
        print("Current Position: ", Vehicle.GetHorizontalPosition(self))
        print("Current speed: ", Vehicle.GetCurrentSpeed(self))
        print("Current vertical position: ", self.__VerticalPosition)

    def GetVerticalPosition(self):
        return self.__VerticalPosition
obj = Vehicle
obj2 = Helicopter


#main
#main
Car = Vehicle("Tiger", 100, 20)
Heli1 = Helicopter("Lion", 350, 40, 3, 100)
Car.IncreaseSpeed()
Car.IncreaseSpeed()
print(Car.GetHorizontalPosition())
print("")
Heli1.IncreaseSpeed()
Heli1.IncreaseSpeed()
Heli1.OutputInfo()
'''
Animal = [""] * 20 #Animal: ARRAY[1:20] OF STRING
Colour = [""] * 10 #Colour: ARRAY[1:10] OF STRING
AnimalTopPointer = 0 #INTEGER
ColourTopPointer = 0 #INTEGER

def PushAnimal(DataToPush): #PushAnimal: FUNCTION, DataToPush: STRING
    global Animal, AnimalTopPointer
    if AnimalTopPointer == 20:
        return False
    else:
        Animal[AnimalTopPointer] = DataToPush
        AnimalTopPointer = AnimalTopPointer +1
        return True

def PopAnimal(): #PopAnimal: PROCEDURE
    global Animal, AnimalTopPointer
    ReturnData = "" #STRING
    if AnimalTopPointer == 0:
        return ""
    else:
        ReturnData = Animal[AnimalTopPointer - 1]
        AnimalTopPointer = AnimalTopPointer -1
        return ReturnData

def PushColour(DataToPush): #PushColour: FUNCTION, DataToPush: STRING
    global Colour, ColourTopPointer
    if Colour == 20:
        return False
    else:
        Colour[ColourTopPointer] = DataToPush
        ColourTopPointer = ColourTopPointer +1
        return True

def PopColour(): #PopColour: PROCEDURE
    global Colour, ColourTopPointer
    ReturnData = "" #STRING
    if ColourTopPointer == 0:
        return ""
    else:
        ReturnData = Colour[ColourTopPointer - 1]
        ColourTopPointer = ColourTopPointer -1
        return ReturnData

def ReadData(): #ReadData: PROCEDURE
    try:
        file = open("ColourData.txt", 'r')
        file2 = open("AnimalData.txt", 'r' )
        for i in range(10):
            line = file.readline().strip()
            PushColour(line)
        for j in range(20):
            line2 = file2.readline().strip()
            if line2 != "":
                PushAnimal(line2)
    except ValueError:
        print("File Not Found")

def OutputItem(): #OutputItem: PROCEDURE

    thisanimal = PopAnimal() #thisanimal: STRING
    thiscolour = PopColour() #thiscolour: STRING
    if thisanimal != "" and thiscolour != "":
        print(thiscolour, thisanimal)
    elif thisanimal != "" and thiscolour == "":
        PushAnimal(thisanimal)
        print("No colour")
    elif thiscolour != "" and thisanimal == "":
        PushColour(thiscolour)
        print("No animal")
#main
ReadData()
OutputItem()
OutputItem()
OutputItem()
OutputItem()
print(Animal)
print(Colour)
'''