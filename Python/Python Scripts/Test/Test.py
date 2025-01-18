
'''
global freep, startp,root,itemp

freep = 0
startp =-1

class Node:
    #data : Integer
    #right : Integer
    #left :Integer
    data = 0
    right = 0
    left = 0

tree = [Node() for _ in range(10)]
for x in range(10):
    tree[x].right = -1
    tree[x].left = x +1
tree[9].left = -1
root = -1

def inserttree(item):
    global freep, root
    if freep == -1:
        print("Tree is full")
    else:
        itemp = freep
        freep = tree[freep].left
        startp = root
        if startp == -1:
            root = itemp
        else:
            while startp != -1:
                oldp = startp
                if tree[startp].data > item:
                    moveleft = True
                    startp = tree[startp].left
                else:
                    moveleft = False
                    startp = tree[startp].right
            if moveleft == False:
                tree[oldp].right = itemp
            else:
                tree[oldp].left = itemp
    tree[itemp].data = item
    tree[itemp].left = -1
    tree[itemp].right = -1

inserttree("A")
'''
'''
mydata = [0] * 10
mypointers  = [-1] *10
global startp, freep
startp = -1
freep = 0

for i in range(9):
    j = i+1
    mypointers[i] = j


def AddElement(thisdata):
    global startp, freep
    if freep == -1:
        print("List is full")
    else:
        tempp = startp
        startp = freep
        freep = mypointers[freep]
        mydata[startp] = thisdata
        mypointers[startp] = tempp
print("Before:")
print(mydata)
print(mypointers)
print("")
print("")
AddElement("A")
AddElement("B")
AddElement("C")
AddElement("C")
AddElement("C")
AddElement("C")
print("After:")
print(mydata)
print(mypointers)

def DeleteItem(item):
    global startp, freep, mypointers, mydata
    if startp == -1:
        print("list is empty")
    else:

        index = startp
        while mydata[index] != item and index != -1:
            oldIndex = index
            index = mypointers[index]
        if index == -1:
            print("not found")
        else:
            if oldIndex == -1:  # Item to delete is at the start
                startp = mypointers[index]
            else:
                mypointers[oldIndex] = mypointers[index]  # Update previous node's pointer

            # Add the deleted node to the free list
            mypointers[index] = freep
            freep = index


print("")
print("")
DeleteItem('B')
print(mydata)
print(mypointers)
'''