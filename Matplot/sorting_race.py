import time
import matplotlib.pyplot as plt
import numpy as np

def generate_list(n):
    return np.random.randint(0,1000,n).tolist()
def bubble(arr):
    for i in range(len(arr)):
        for j in range(len(arr)-i-1):
            if arr[j]>arr[j+1]:
                temp = arr[j]
                arr[j] = arr[j+1]
                arr[j+1] = temp
    return arr
def insertion(arr):
    for i in range(len(arr)):
        key = arr[i]
        j = i-1
        while j>=0 and arr[j]>key:
            arr[j+1] = arr[j]
            j -= 1
        arr[j +1 ] = key
    return arr
def mergesort(arr):
    if len(arr) <= 1:
        return arr
    mid = len(arr)//2
    left = mergesort(arr[:mid])
    right = mergesort(arr[mid:])

    return merge(left,right)
def merge(left, right):
    sorted_arr = []
    i = j = 0
    while i<len(left) and j<len(right):
        if left[i] > right[j]:
            sorted_arr.append(right[j])
            j+=1
        else:
            sorted_arr.append(left[i])
            i += 1
    sorted_arr.extend(left[i:])
    sorted_arr.extend(right[j:])
    return sorted_arr
def time_sort(sorter, data):
    start = time.perf_counter()
    result = sorter(data)
    end = time.perf_counter()
    return end-start
def plot_race(ax, n, tb, ti, tm, tp):
    ax.plot(n, tb, "o-", color="red", label="Bubble")
    ax.plot(n, ti, "o-", color="blue", label="Insertion")
    ax.plot(n, tm, "o-", color="purple", label="Merge")
    ax.plot(n, tp, "o-", color="green", label="sorted()")
    ax.set_xlabel("List size (n)")
    ax.set_ylabel("Time (s)")

def plot_loglog(ax, n, tb, ti, tm, tp):
    plot_race(ax, n, tb, ti, tm, tp)

    n = np.array(n)
    c = tb[-1] / n[-1]**2
    ax.plot(n, c * n**2, "--", color="gray", label="n² reference")

    ax.set_xscale("log")
    ax.set_yscale("log")

def plot_cases(ax, n):
    data = generate_list(n)
    t_sorted = time_sort(insertion, sorted(data))
    t_random = time_sort(insertion, data.copy())
    t_reverse = time_sort(insertion, sorted(data, reverse=True))

    ax.bar(["Sorted", "Random", "Reverse"], [t_sorted, t_random, t_reverse],
           color=["green", "orange", "red"])
    ax.set_ylabel("Time (s)")

def plot_noise(ax, sizes):
    means = []
    stds = []
    for n in sizes:
        data = generate_list(n)
        runs = []
        for _ in range(5):
            runs.append(time_sort(mergesort, data))
        means.append(np.mean(runs))
        stds.append(np.std(runs))

    means = np.array(means)
    stds = np.array(stds)
    ax.plot(sizes, means, "o-", color="purple", label="Mean of 5 runs")
    ax.fill_between(sizes, means - stds, means + stds, color="purple", alpha=0.3)
    ax.set_xlabel("List size (n)")
    ax.set_ylabel("Time (s)")

sizes = [100, 200, 400, 800, 1600, 3200]

tb = []
ti = []
tm = []
tp = []

for n in sizes:
    data = generate_list(n)

    tb.append(time_sort(bubble, data.copy()))
    ti.append(time_sort(insertion, data.copy()))
    tm.append(time_sort(mergesort, data.copy()))
    tp.append(time_sort(sorted, data.copy()))

    print(n, tb[-1], ti[-1], tm[-1], tp[-1])

fig, ax = plt.subplots(2, 2, figsize=(12, 8))

plot_race(ax[0,0], sizes, tb, ti, tm, tp)
ax[0,0].set_title("The race")
ax[0,0].legend()

plot_loglog(ax[0,1], sizes, tb, ti, tm, tp)
ax[0,1].set_title("Proof (log-log)")
ax[0,1].legend()

plot_cases(ax[1,0], 2000)
ax[1,0].set_title("Insertion sort: best, average, worst (n = 2000)")

plot_noise(ax[1,1], sizes)
ax[1,1].set_title("Noise (merge sort)")
ax[1,1].legend()

fig.suptitle("Sorting Race")
fig.tight_layout()
fig.savefig("sorting_race.png", dpi=150)
plt.show()
