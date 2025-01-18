'''
mylist = [""] * 10
mypointers = [0] * 10
freep = 0
startp = -1
x = 0

for x in range(len(mypointers) - 1):
    mypointers[x] = x + 1
mypointers[9] = -1

print(mypointers)

def insert(item):
    global mypointers, mylist, freep, startp
    if freep == -1:
        print("List is full")
    else:
        temp = startp
        startp = freep
        freep = mypointers[freep]  # Assign the value from mypointers, not the list itself
        mylist[startp] = item
        mypointers[startp] = temp
insert("A")
insert("B")
print(mylist)
print(mypointers)
'''

class Character:
    name = ""
    Xpos = 0
    Ypos = 0

    def __init__(self, Name, xpos, ypos):
        self.name = Name
        self.Xpos = xpos
        self.Ypos = ypos

    def getXpos(self):
        return self.Xpos
    def getYpos(self):
        return self.Ypos
    
    def setXpos(self, Value):
        self.Xpos = self.Xpos + Value
        if self.Xpos > 10000:
            self.Xpos = 10000
        elif self.Xpos < 0:
            self.Xpos = 0
    def setYpos(self, Value):
        self.Ypos = self.Ypos + Value
        if self.Ypos > 10000:
            self.Ypos = 10000
        elif self.Ypos < 0:
            self.Ypos = 0
    def Move(self, dir):
        if dir == "up":
            self.setYpos(+10)
        elif dir == "down":
            self.setYpos(-10)
        elif dir == "right":
            self.setXpos(+10)
        elif dir == "left":
            self.getXpos(-10)

Jack = Character("Jack", 50, 50)

class BikeCharacter(Character):
    def __init__(self, Name, xpos, ypos):
        super().__init__(Name, xpos, ypos)
    
    def Move(self, dir):
        if dir == "up":
            self.setYpos(+20)
        elif dir == "down":
            self.setYpos(-20)
        elif dir == "right":
            self.setXpos(+20)
        elif dir == "left":
            self.getXpos(-20)

Karla = BikeCharacter("Karla", 100, 50)

def Input():
    charname = input(str("Enter Character Name:  "))
    if (charname == "Jack"):
        direction = input(str("Enter direction: "))
        Jack.Move(direction)
        print("Jack's new position is X = ", Jack.getXpos(), " Y = ", Jack.getYpos())

    elif(charname == "Karla"):
        direction = input(str("Enter direction: "))
        Karla.Move(direction)
        print("Karla's new position is X = ", Karla.getXpos(), " Y = ", Karla.getYpos())

Input()