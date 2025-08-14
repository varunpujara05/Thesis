## This program generates Identity element on square lattice ASM
import numpy as np
import matplotlib as mpl
import matplotlib.pyplot as plt
import matplotlib.animation as animation
import matplotlib.colors as colors
from matplotlib.colors import ListedColormap


N = 100
zc = 4.0
alpha = 0.00

# populate grid NxN with uniform 0
grid = np.full((N,N),0.0)

def update(data):
  global grid
  # add particle
  for i in range(1,N-1):grid[i, 1] +=1
  for i in range(1,N-1):grid[i, N-2] +=1
  for i in range(1,N-1):grid[1, i] +=1
  for i in range(1,N-1):grid[N-2, i] +=1

  # copy grid
  newGrid = grid.copy()
  # apply Toppling rules
  unstable = True
  while unstable:
    unstable = False
    for i in range(1,N-1):
      for j in range(1,N-1):
        if grid[i, j]  >= zc:
            newGrid[i, j] -= 4.0
            newGrid[i-1, j] += 1.0
            newGrid[i+1, j] += 1.0
            newGrid[i, j-1] += 1.0
            newGrid[i, j+1] += 1.0
            unstable=True
    grid = newGrid.copy()


    u, i = np.unique(newGrid, return_inverse=True)
    nnewGrid = i.reshape(newGrid.shape)

  # update data
  mat.set_data(nnewGrid)
  vmin = np.nanmin(nnewGrid)
  vmax = np.nanmax(nnewGrid)
  grid = newGrid
  plt.title("Addition step = %d"%data)
  return [mat]


# set up animation
fig, ax = plt.subplots()
cmap = ListedColormap(['#7a0001', '#ffbf00', 'w', '#bc153b'])
mat = ax.matshow(grid,cmap=cmap,vmin=0, vmax=4)
#mat = ax.matshow(grid,cmap=plt.cm.coolwarm,vmin=0, vmax=4)
plt.axis('off')
#fig.colorbar(mat)
ani = animation.FuncAnimation(fig, update, frames=2000, interval=1, blit=False, repeat=False)
plt.show()
#ani.save('animation.mp4', writer='imagemagick', fps=100)
#ani.save('animation.gif', writer='imagemagick', fps=200)
#ani.save('basic_animation.mp4', fps=2000, extra_args=['-vcodec', 'libx264'])
