
MyList = [""]*10  #ARRAY OF STRING
MyPoint = [0]*10    #ARRAY OF INTEGER
FreeP = 0   #INTERGER
StartP = 0  #INTERGER
def PointerInitialisation():
    for i in range(10):
        j = i
        if i <= 8:
            MyPoint[i] = j+1
        else:
            MyPoint[i] = -1
    print(MyPoint)
PointerInitialisation()



def LinkedList(item):
    global FreeP, StartP, MyList, MyPoint
    if FreeP == -1:
        print("List Full")
    else:
        tempP = StartP
        StartP = FreeP
        FreeP = MyPoint[FreeP]
        MyList[StartP] = item
        MyPoint[StartP] = tempP
        print(MyList)
        print(MyPoint)


LinkedList("A")
LinkedList("B")
LinkedList("C")
LinkedList("D")
LinkedList("E")
LinkedList("F")
LinkedList("G")
LinkedList("H")
LinkedList("I")
LinkedList("J")
LinkedList("K")



def SearchList(x):
    global StartP    
    currentIndex = StartP   
    found = False
    count = 0
    while found == False and currentIndex != -1:
        if MyList[currentIndex] == x:
            found = True
        else:
            currentIndex = MyPoint[currentIndex]
    return currentIndex
SearchList(str(input("Search term:   ")))



def Delete(item):
    global FreeP , StartP
    if StartP == -1:
        print ("List is empty")
    else:
        currentIndex = StartP
        while MyList[currentIndex] != item and currentIndex != -1:
            oldindex = currentIndex
            currentIndex = MyPoint[currentIndex]
        if currentIndex ==-1:
            print("Item not found")
        else:
            if currentIndex == StartP:
                StartP = MyPoint[StartP]
                MyPoint[currentIndex] = FreeP
                FreeP = currentIndex
            else:
                tempP = MyPoint[currentIndex]
                MyPoint[currentIndex] = FreeP
                FreeP = currentIndex
                MyPoint[oldindex] = tempP
Delete("F")
LinkedList("Z") 