import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

heights = [1, 1, 1, 1, 1]

fig, ax = plt.subplots()
bars = ax.bar(range(5), heights, color="gray")   # capture the bars
ax.set_ylim(0, 10)                               # fixed y-axis, so it doesn't rescale

def steps():                                     # generator: one frame's info per yield
    for frame in range(20):
        i = frame % 5                            # which bar to change this frame
        heights[i] += 0.4
        yield i

def update(i):                                   # receives each value the generator yields
    for k in range(5):
        bars[k].set_height(heights[k])           # modify the existing bars
        bars[k].set_color("gray")
    bars[i].set_color("red")                     # highlight the one that just changed
    ax.set_title(f"Raised bar {i}")

anim = FuncAnimation(fig, update, frames=steps(), interval=200, repeat=False)
plt.show()