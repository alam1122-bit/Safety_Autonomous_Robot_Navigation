import numpy as np
import matplotlib.pyplot as plt

# Robot starting position

robot_position = np.array([0.0, 0.0])

# Destination (Goal)

robot_final_position = np.array([10.0, 8.0])

# Robot's movement speed

step_size = 0.2

# store robot's movement history
r_history = [robot_position.copy()]

while np.linalg.norm(robot_final_position - robot_position) > step_size:  # find magnitute of distance

  # Calculate direction toward destination
  direction = robot_final_position - robot_position #(a-c,b-d) = (x,y)

  # normalize direction
  direction = direction / np.linalg.norm(direction) # (x,y)/|x,y| unit vector

  # robot move
  robot_position = robot_position + step_size * direction # [robot init position + (step_size * unit_vector)]

  # save new position
  r_history.append(robot_position.copy())

# Convert trajectory into an array

robot_position = robot_final_position.copy()
r_history.append(robot_position.copy())
print(r_history)

r_history = np.array(r_history)
x_positions = r_history[:, 0]
y_positions = r_history[:, 1]

plt.figure(figsize=(8, 6))

plt.plot(x_positions, y_positions, marker='o', label='Robot Path')

plt.scatter(0, 0, color='green', label='Start',zorder=3)
plt.scatter(10, 8, color='red', label='Goal',zorder=3)


plt.xlabel("X Position")
plt.ylabel("Y Position")

plt.title("Robot Navigation Trajectory")

plt.legend()
plt.grid(True)

plt.show()

import os
from google.colab import drive
drive.mount('/content/drive')
np.save('/content/r_history.npy', r_history)

print(os.path.exists('/content/r_history.npy'))

np.save('/content/drive/MyDrive/r_history.npy', r_history)

np.save('/content/drive/MyDrive/step_size.npy', step_size)
