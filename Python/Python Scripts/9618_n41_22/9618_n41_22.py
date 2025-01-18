
DataArray = [0] *100

def ReadFile():
    global DataArray
    try:
        file = open("IntegerData.txt", 'r')
        for i in range(99):
            line = file.readline().strip()
            DataArray[i] = int(line)
        file.close()
    except(IOError):
        print("File not found")



def FindValue():
    count = 0
    thisinput = int(input("Enter your number: "))
    while thisinput<1 and thisinput>100:
        thisinput = int(input("Enter your number: "))
    for j in range(100):
        if thisinput == DataArray[j]:
            count = count +1

    return count

def BubbleSort():
    for x in range(len(DataArray)-1):
        for y in range(len(DataArray) -x -1):
            if DataArray[y] > DataArray[y+1]:
                temp = DataArray[y]
                DataArray[y] = DataArray[y+1]
                DataArray[y+1] = temp


#main
ReadFile()
BubbleSort()
print(DataArray)
print("number of times found= ",FindValue())