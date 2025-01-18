#Q1
'''player = []

def ReadHighScores():
    file = open("HighScroe.txt" , 'r')
    for i in range(10):
        line = file.readline().strip()
        player.append(line)
    file.close()
    print(player)
ReadHighScores()
def OutputHighScores():
    global player
    for i in range(10):
        thisline = player[i]
        string = thisline[0:3]
        number = thisline[3:len(thisline)]
        print(string, number)
OutputHighScores()
flag = False
numflag = False
num = 0
thisinput = str(input("Your name and Score: "))
string = thisinput[0:3]
number = thisinput[3:len(thisinput)]

while flag == False:
    if string.isalpha() and number.isdigit():
        if int(number) >= 1 and int(number) <= 100000:
            appendval = string.capitalize,number
            print("Success")
            player.append(appendval)
            flag = True
        else:
            thisinput = str(input("Your name and Score: "))
            string = thisinput[0:3]
            number = thisinput[3:len(thisinput)]
    else:
        thisinput = str(input("Your name and Score: "))
        string = thisinput[0:3]
        number = thisinput[3:len(thisinput)]
def BubbleSort(name, score):
    global player
    ub = len(player)
    for i in range(ub):
        for j in range(0, ub-i-1):
            line = player[j]
            name = line[0:3]
            score = line[3:len(line)]
            line2 = player[j + 1]
            score2 = line2[3:len(line2)]
            if int(score) > int(score2):
                temp = player[j]
                player[j] = player[j+1]
                player[j+1] = temp
    return player
BubbleSort("FYT" , 1234)
print(player)'''

#Q2
class Baloon():
    def __init__(self, color, defenceitem):
        self.__Health = 100
        self.__Color = color
        self.__DefenceiT = defenceitem
    def ChangeHealth(self,change):
        self.__Health += change
    def GetDefenceItem(self):
        return self.__DefenceiT
    def CheckHealth(self):
        if self.__Health <= 0:
            return True
        else:
            return False
thiscolor = str(input("Enter colour: "))
thisitem = str(input("Enter your item: "))
Baloon1 = Baloon(color= thiscolor, defenceitem=thisitem)

def Defend(MyBaloon):
    change = int(input("Enter enemy strength: "))
    MyBaloon.ChangeHealth(-change)
    if  MyBaloon.CheckHealth() == True:
        print("Health is zero ")
    else:
        print("Defence Success")
    return MyBaloon
Defend(Baloon1)
