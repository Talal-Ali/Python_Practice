import numpy as np
import matplotlib.pyplot as mt
fig, ax = mt.subplots(2,2)
def random(n):
    l = []
    l = np.random.randint(1,7, n)
    l2 = np.random.randint(1,7, n) 
    return l, l2
def scatter(arr, arr2, ax,n):
    temp = []
    for i in range(n):
        temp.append(i+1)
    ax.scatter(temp, arr, color= "red", alpha=0.5)
    ax.scatter(temp, arr2, color= "blue", alpha= 0.5)
    ax.set_xlabel("Number of rolls")
    ax.set_ylabel("Value of die")
def cummulative_avg(arr,arr2, ax):
    i = np.arange(1, len(arr)+1)
    arr = np.cumsum(arr)/i
    arr2 = np.cumsum(arr2)/i

    ax.plot(i, arr, color="red")
    ax.plot(i,arr2,color="blue")
    ax.axhline(3.5, linestyle="--", color="black")
    ax.set_xlabel("No. of rolls")
def theory(arr,arr2, ax):
    dic = {s:0 for s in range(2,13)}
    for i in range(1,7):
        for j in range(1,7):
            dic[i+j] +=1
    
    for i in range(2,13):        
        dic[i] /= 36
    obs = {s: 0 for s in range(2, 13)}
    sums = arr + arr2
    for s in range(2,13):
        obs[s] = np.sum(sums == s)/len(sums)
    x = np.arange(2,13)
    ax.bar(x, list(obs.values()), label="Observed", color="green")
    ax.plot(x, list(dic.values()), "o-", color="red", label="Theory")
    ax.set_ylabel("Probability")
    ax.set_xlabel("Sum of 2 die")
    ax.legend()
def histogram(arr, arr2, ax):
    sums = arr + arr2
    bins = np.arange(1.5, 13.5, 1)
    ax.hist(sums, bins=bins, color="green", edgecolor="black")
    ax.set_xlabel("Sum of 2 dice")
    ax.set_ylabel("Count")

l1,l2 = random(100)
scatter(l1,l2,ax[1,1],100)
cummulative_avg(l1,l2,ax[0,0])
theory(l1, l2, ax[0,1])
histogram(l1,l2,ax[1,0])
mt.show()