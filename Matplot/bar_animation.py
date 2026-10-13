import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
import time
import numpy as np


data = np.random.randint(0,600,5)
fig, ax = plt.subplots()
ax.set_ylim(0,max(data))

def bubble(arr):
    for i in range(len(arr)):
        for j in range(len(arr)-i-1):
            if arr[j]>arr[j+1]:
                temp = arr[j]
                arr[j]= arr[j+1]
                arr[j+1] = temp
            yield (arr,j,j+1)
    return arr


    
bars = ax.bar(x=np.arange(1,6), height=data, color="cyan")


def update(step):
    arr, a,b = step
    for i in range(len(arr)):
        bars[i].set_height(arr[i])
        bars[i].set_color("lime")
    bars[a].set_color("red")
    bars[b].set_color("cyan")

anim = FuncAnimation(fig, update, frames=bubble(data), interval=1000, repeat=False)
plt.show()