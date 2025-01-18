ArrayNodes = [[-1 for _ in range(3)] for _ in range(20)]
FreeNode = 6
RootPointer = 0

ArrayNodes[0][0] = 1
ArrayNodes[0][1] = 20
ArrayNodes[0][2] = 5

ArrayNodes[1][0] = 2
ArrayNodes[1][1] = 15

ArrayNodes[2][1] = 3
ArrayNodes[2][2] = 3

ArrayNodes[3][1] = 9
ArrayNodes[3][2] = 4

ArrayNodes[4][1] = 10
ArrayNodes[5][1] = 58
print(ArrayNodes)

def SearchValue(Root, ValueToFind):
    if Root == -1:
        return -1
    else:
        if ArrayNodes[Root][1] == ValueToFind:
            return Root
    
    if ArrayNodes[Root][1] > ValueToFind:
        return SearchValue(ArrayNodes[Root][0], ValueToFind)
    if ArrayNodes[Root][1] < ValueToFind:
        return SearchValue(ArrayNodes[Root][2], ValueToFind)
print(SearchValue(3, 20))

def PostOrder(RootNode):
    if int(RootNode[0]) != -1:
        PostOrder(ArrayNodes[RootNode[0]])
    if int(RootNode[2]) != -1:
        PostOrder(ArrayNodes[RootNode[2]])
    print(str(RootNode[1]))

ReturnVal = SearchValue(RootPointer, 15)
if ReturnVal == -1:
    print("Cannot be found")
else:
    print("Found at: " + str(ReturnVal))
PostOrder(ArrayNodes[RootPointer])


