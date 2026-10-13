import matplotlib.pyplot as plt

fig, ax = plt.subplots()       # fig = the window, ax = the plot area inside it
ax.scatter([1, 2, 3, 4], [1, 4, 9, 16])   # x-values list, y-values list
ax.set_title("My plot")
ax.set_xlabel("x")
ax.grid(True)
plt.show()                     # open the window (always last)