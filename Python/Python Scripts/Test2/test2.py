file = open("Thisfile.txt", 'r')
array = [0] *30
i=0
for i in range(30):
    thisline = file.readline().strip()
    if thisline.isdigit():
        array[i] = int(thisline)


print(array)