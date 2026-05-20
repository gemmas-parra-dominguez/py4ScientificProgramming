import numpy as np
import matplotlib.pyplot as plt

num_points = 10000

# Initialize x and y vectors
sx = np.zeros(num_points)
sy = np.zeros(num_points)

for idx in range(1, num_points):
    # Generate a random number {1, 2, 3}
    k = np.random.randint(1,4)
    # Update the x and y points
    sx[idx] = sx[idx-1]/2 + k-1
    sy[idx] = sy[idx-1]/2 
    if k == 2:
        sy[idx] += 2

plt.plot(sx,sy,'k.',markersize=1)
plt.title('Sierpinski triangle')
plt.show()
print(sx[1:100])