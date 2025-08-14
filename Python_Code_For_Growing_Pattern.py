## Code for generating Growing patter on Z^2
import numpy as np
import matplotlib as mpl
import matplotlib.pyplot as plt
import matplotlib.animation as animation
import matplotlib.colors as colors
from matplotlib.colors import ListedColormap


N = 170  #NXN grid
N0 = 100.0 #Number of particles added in each step at the centre
zc = 4.0 #Threshold height

# populate grid NxN with uniform 2 height
grid = np.full((N,N),2.0)

def update(data):
  global grid
  # add particle
  grid[N//2, N//2] += N0
  # copy grid
  newGrid = grid.copy()
  # apply Toppling rules
  unstable = True
  while unstable:
    unstable = False
    for i in range(N):
      for j in range(N):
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
  plt.title("Addition step =%d"%data)
  if data % 10 == 0:
    # Crop out white strips (value 2 is mapped to white in cmap)
    mask = nnewGrid != 2
    rows = np.where(mask.any(axis=1))[0]
    cols = np.where(mask.any(axis=0))[0]
    if rows.size > 0 and cols.size > 0:
      cropped = nnewGrid[rows[0]:rows[-1]+1, cols[0]:cols[-1]+1]
      plt.imsave(f"step___{data}.png", cropped, cmap=cmap, vmin=0, vmax=4)
    else:
      plt.imsave(f"step___{data}.png", nnewGrid, cmap=cmap, vmin=0, vmax=4)
  return [mat]


# set up animation
fig, ax = plt.subplots()
cmap = ListedColormap(['#7a0001', '#ffbf00', 'w', '#bc153b'])
mat = ax.matshow(grid,cmap=cmap,vmin=0, vmax=4)
#mat = ax.matshow(grid,cmap=plt.cm.coolwarm,vmin=0, vmax=4)
plt.axis('off')
fig.colorbar(mat)
ani = animation.FuncAnimation(fig, update, frames=100, interval=1, blit=True, repeat=False)
#plt.show() #If you want to save gif, comment out this line and uncomment next line.
ani.save('animation_550.gif', writer='imagemagick', fps=100)
