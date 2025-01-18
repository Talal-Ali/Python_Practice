#LinkedList
mylist = [""] * 10
mypointers = [0] * 10
freeP= 0
startp = -1

for i in range(9):
    mypointers[i] = i +1
mypointers[9] = -1
print(mypointers)

def insert(item):
    global freeP, startp, mylist, mypointers
    if freeP == -1:
        print("list is full")
    else:
        tempP = startp
        startp = freeP
        freeP = mypointers[startp]
        mylist[startp] = item
        mypointers[startp] = tempP

for i in range(10):
    data = chr(65 + i)
    insert(data)
print(mypointers)
print(mylist)

def search(item):
    found = False
    index = startp
    while found == False and index !=-1:
        if mylist[index] == item.capitalize():
            found = True
        else:
            index = mypointers[index]
    if found == True:
        return index + 1
    else:
        return None
print(search("j"))

def deleteitem(item):
    global startp, freeP, mylist, mypointers

    if startp == -1:
        print("List empty")
    else:
        index = startp
        while mylist[index] != item and index !=-1:
            oldindex = index
            index = mypointers[index]
        if index == -1:
            print("Not found")
        else:
            if index == startp:
                startp = mypointers[startp]
                mypointers[index] = freeP
                freeP = index
            else:
                tempP = mypointers[index]
                mypointers[index] = freeP
                freeP = index
                mypointers[oldindex] = tempP
deleteitem("J")
print("After deleting: ")
print(mylist)
print(mypointers)
print(search("J"))