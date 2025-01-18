
class node:
    #data: integer
    #nextNode: integer
    def __init__(self, Data, NextNode):
        self.data = Data
        self.nextNode = NextNode
startPointer = 0
emptyList = 5
LinkedList = [node(-1,-1) for _ in range(10)]

LinkedList = [node(1,1), node(5,4), node(6,7), node(7,-1),
              node(2,2), node(0,6), node(0,8), node(56,3),
              node(0,9), node(0,-1)]

def outputNodes(list, sp):
    index = sp
    while index != -1:
        thisdata = str(list[index].data)
        thispointer = list[index].nextNode
        print(thisdata)

        index = list[index].nextNode

def addNode(linkedList, currentPointer, emptyList):
    dataToAdd = input("Enter the data to add")
    if emptyList <0 or emptyList > 9:
        return False
    else:
        newNode = node(int(dataToAdd), -1)
        linkedList[emptyList] = (newNode)
        previousPointer = 0
        while(currentPointer != -1):
            previousPointer = currentPointer
            currentPointer = linkedList[currentPointer].nextNode
        linkedList[previousPointer].nextNode = emptyList
        emptyList = linkedList[emptyList].nextNode
        return True
addNode(LinkedList, 4, 4)

'''
global arrayData
arrayData = [10,5,6,7,1,12,13,15,21,8]

def linearSearch(searchT):
    flag = False
    for i in range(10):
        if searchT == arrayData[i]:
            flag = True
            break
    return flag

thisinput = int(input("Enter your search term: "))
if linearSearch(thisinput) == False:
    print("Value Not found")
else:
    print("Value is found")

def bubbleSort():
    for x in range(len(arrayData) -1):
        for y in range(len(arrayData) - x -1):
            if arrayData[y] < arrayData[y+1]:
                temp = arrayData[y]
                arrayData[y] = arrayData[y+1]
                arrayData[y+1] = temp
bubbleSort()
print(arrayData)
'''
class TreasureChest:
    #question : String
    #answer : Integer
    #points : Integer
    def __init__(self, Qs, Ans, Points):
        self.__question = Qs
        self.__answer = Ans
        self.__points = Points
    def getQuestion(self):
        return self.__question
    def checkAnswer(self, userAns):
        if userAns == self.__answer:
            return True
        else:
            return False
    def getPoints(self, NoOfAtt):
        if NoOfAtt == 1:
            thisp = self.__points
        elif NoOfAtt == 2:
            thisp = int(self.__points / 2)
        elif NoOfAtt == 3 or NoOfAtt == 4:
            thisp = int(self.__points/4)
        else:
            thisp = 0
        return thisp
arrayTreasure = [TreasureChest("",0,0)]
def readData():
    try:
        file = open("TreasureChestData.txt" , 'r')

        for i in range(1,15,3):
            question = str(file.readline().strip())
            answer = int(file.readline(i+1).strip())
            points = int(file.readline(i+2).strip())
            treasurechest = TreasureChest(question, answer, points)
            arrayTreasure.append(treasurechest)
        file.close()
    except(IOError):
        print("file not found")
#main
readData()
print("Enter your question number")
thisin = int(input("Enter your desired qs(1-5): "))
while thisin>5 or thisin<1:
    print("Enter Valid Number must be between 1 and 5")
    thisin = int(input("Enter your desired qs(1-5): "))
print(arrayTreasure[thisin].getQuestion())
thisanswer = int(input("Enter your answer: "))
flag = False
attempts = 1
Tpoints = 0
while flag == False:
    if arrayTreasure[thisin].checkAnswer(thisanswer) == False:

        print("try again: ")
        thisanswer = int(input("Enter your answer: "))
        attempts = attempts + 1
    else:
        print("You got ", arrayTreasure[thisin].getPoints(attempts), " points")
        Tpoints = int(arrayTreasure[thisin].getPoints(attempts))
        flag = True
