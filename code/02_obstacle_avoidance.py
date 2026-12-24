import numpy as np
import matplotlib.pyplot as plt
from google.colab import drive

# drive.mount('/content/drive')

# Load previous notebook data
r_history = np.load('/content/drive/MyDrive/r_history.npy')

# Extract X and Y coordinates
x_positions = r_history[:, 0]
y_positions = r_history[:, 1]

# Robot starting position
robot_position = np.array([0.0, 0.0])

# Goal position
robot_final_position = np.array([10.0, 8.0])

# Obstacle position
obstacle_position = np.array([5.0, 4.0])

# Obstacle radius
obstacle_radius = 1.0

from matplotlib.patches import Circle

plt.figure(figsize=(8, 6))

plt.plot(x_positions, y_positions,
         color='blue', label='Robot Path')

plt.scatter(0, 0, color='green', s=100, label='Start')
plt.scatter(10, 8, color='red', s=100, label='Goal')

# Draw obstacle
obstacle = Circle(
    obstacle_position,
    obstacle_radius,
    color='gray',
    label='Obstacle'
)

plt.gca().add_patch(obstacle)

plt.xlabel("X Position")
plt.ylabel("Y Position")
plt.title("Robot Navigation with Obstacle")

plt.legend()
plt.grid(True)
plt.axis('equal')
plt.show()

distances = np.linalg.norm(
    r_history - obstacle_position,
    axis=1
)

# print("Distances:", distances)
min_distance = np.min(distances) # min value

min_index = np.argmin(distances) # index of min value

closest_position = r_history[min_index]

print("Minimum distance:", min_distance)
print("Closest position:", closest_position)

collision = distances <= obstacle_radius

print("Collision:", collision)

# Positions where collision occurred
collision_positions = r_history[collision]

# Positions where no collision occurred
safe_positions = r_history[~collision]



plt.figure(figsize=(8, 6))

# Safe positions
plt.scatter(
    safe_positions[:, 0],
    safe_positions[:, 1],
    color='green',
    s=30,
    label='Safe Positions'
)

# Collision positions
plt.scatter(
    collision_positions[:, 0],
    collision_positions[:, 1],
    color='red',
    s=40,
    label='Collision Positions'
)

# Obstacle
obstacle = Circle(
    obstacle_position,
    obstacle_radius,
    color='gray',
    alpha=0.4,
    label='Obstacle'
)

plt.gca().add_patch(obstacle)

# Start and Goal
plt.scatter(0, 0, color='blue', s=100, label='Start')
plt.scatter(10, 8, color='orange', s=100, label='Goal')

plt.xlabel("X Position")
plt.ylabel("Y Position")
plt.title("Safe and Collision Positions")

plt.legend()
plt.grid(True)
plt.axis('equal')
plt.show()
