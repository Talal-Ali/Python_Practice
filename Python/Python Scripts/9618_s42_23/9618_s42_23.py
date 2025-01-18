"""
Animals = [""] *10 # ARRAY[1:10] of STRING

Animals = ["horse", "lion", "rabbit", "mouse", "bird", "deer", "whale", "elephant", "kangaroo", "tiger"]

def SortDescending():
    #ArrayLength: INTEGER
    #Temp : STRING
    global Animals
    ArrayLength = len(Animals)
    for x in range(ArrayLength - 1):
        for y in range(ArrayLength -x -1):
            if Animals[y][0:2] < Animals[y+1][0:2]:
                Temp = Animals[y]
                Animals[y] = Animals[y+1]
                Animals[y+1] = Temp
#main
SortDescending()
print(Animals)
"""
#Q2
"""
class Saledata: #TYPE Saledata
    #ID : STRING
    #quantity: INTEGER
    ID = ""
    quantity = -1
    def __init__(self, Id="", Quantity = -1):
        self.ID = Id
        self.quantity = Quantity

#CircularQueue: ARRAY[1:5] OF Saledata
#Head: INTEGER
#Tail: INTEGER
#NumberOfItems: INTEGER
CircularQueue = [Saledata() for i in range(5)]
global Head,Tail, NumberOfItems
Head = 0
Tail = 0
NumberOfItems = 0


def EnQueue(Record):
    global Head, Tail, NumberOfItems
    if NumberOfItems == 5:
        print("Queue is full")
        return -1
    else:
        CircularQueue[Tail] = Record
        if Tail ==4:
            Tail = 0
        else:
            Tail +=1
        NumberOfItems +=1
        return 1
def DeQueue():
    global Head, Tail, NumberOfItems
    if NumberOfItems == 0:
        print("Queue is empty")
        return ""
    else:
        temp = CircularQueue[Head]
        NumberOfItems -= 1
        if NumberOfItems == 0:
            Head = 0
            Tail = 0
        else:
            Head +=1
            if Head >5:
                Head = 0
        return temp
def EnterRecord():
    saledata = Saledata(str(input("Enter Id: ")), int(input("Enter Quantity: ")))

    if EnQueue(saledata) == -1:
        print("Full")
    else:
        print("Stored")
EnterRecord()
EnterRecord()
EnterRecord()
EnterRecord()
EnterRecord()
DeQueue()
EnterRecord()
for i in range(5):
    print(CircularQueue[i].ID, "     ", CircularQueue[i].quantity)
"""

#Q3
count = 0
class Employee:
    #HourlyPay: REAL
    #EmployeeNumber: STRING
    #JobTitle: STRING
    #PayYear2022: ARRAY[0:51] OF REAL
    HourlyPay = 0.0
    EmployeeNumber = 0
    JobTitle = ""
    PayYear2022 = []
    def __init__(self, hourlypay, empno, jobtitle):
        self.HourlyPay = hourlypay
        self.EmployeeNumber = empno
        self.JobTitle = jobtitle
        self.PayYear2022 = [0.0]* 52

    def GetEmployeeNumber(self):
        return self.EmployeeNumber


    def SetPay(self, week_no, noofhours):
        global count
        self.pay = week_no * noofhours * self.HourlyPay

        self.PayYear2022[count] = self.pay
        count +=1
    def GetTotalPay(self):
        self.total = 0
        for i in range(self.PayYear2022):
            self.total = self.total + self.PayYear2022[i]
        return self.total

class Manager(Employee):
    #BonusValue: REAL
    def __init__(self, bonusval, MhourlyPay, Mempno, Mjobtitle):
        Employee.__init__(self, MhourlyPay, Mempno, Mjobtitle)
        self.BonusValue = bonusval

    def SetPay(self, week_no, noofhours):
        perc = 1.0+ (self.BonusValue/100)
        self.pay = week_no * perc* noofhours

#main
EmployeeArray = [Employee() for i in range(8)]
Pay = 0.00
ID = ""
Bonus = 0.00
Title = ""
Temp = ""
try:
    TextFile = "Employees.txt"
    File = open(TextFile, 'r')
    for x in range(0, 8):
        Pay = float(File.readline())
        ID = File.readline()
        Temp = File.readline()
        try:
            Bonus = float(Temp)
            Title = File.readline()
            EmployeeArray.append(Manager(ID, Pay, Title, Bonus))
        except:
            Title = Temp
            EmployeeArray.append(Employee(ID, Pay, Title))
    File.close()
except IOError:
    print("File not found")