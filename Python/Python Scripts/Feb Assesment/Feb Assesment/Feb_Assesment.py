#Stack
Stackarray = [""]*10
stackp = -1
def Push(x):
    global stackp, Stackarray
    if stackp == 10:
        print("stack is full")
    else:
        stackp +=1
        Stackarray[stackp] = x
        
        print("item added")

def Pop():
    global stackp,Stackarray
    if stackp == -1:
        print("Stack Empty")
        
    else:
        
        Stackarray[stackp] = ""
        print("removed")
        stackp -=1

#Queue
head = -1
tail = -1
Num = 0
Queue = [""]*10

def EnQueue(x):
    global tail,Num,Queue
    if Num == 10:
        print("Queue is full")
        tail = 0
    else:
        tail +=1
        if tail >9:
            tail = 0
        Queue[tail] = x
        Num +=1

def Dequeue():
    global Num, head, Queue,tail
    if Num == 0:
        print("Queue is Empty")
        return ""
    else:
        item = Queue[head]
        
        Num -=1
        if Num == 0:
            head = -1
            tail = -1
        else:
            head+=1
            if head == len(Queue) -1:
                head = 0
        Queue[head] = ""
        return item

#linked list
LinkedList = [""]*10
Pointers = [-1,0,1,2,3,4,5,6,7,8,9,-1]
start = 0

