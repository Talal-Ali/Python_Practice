#part 1 a
DataArray = []
#part 1 b
def ReadFile():
    try:
        file = open("IntegerData.txt" , 'r')
        for i in range(100):
            line = int(file.readline())
            DataArray.append(line)
    except IOError:
        print ("File Not Found")
ReadFile()
print(DataArray)

#part 1 c
def FindValues():
    n = int(input("Enter your Search:             "))
    found = False
    j= 0
    while(found == False and j <= 99):
        if DataArray[j] == n:
            found = True
        else:
            j = j+1
    return found
            

print(FindValues())

def Rand():
    file = open("IntegerData.txt" , 'w')
    while()