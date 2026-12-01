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

while np.linalg.norm(robot_final_position - robot_position) > step_size:

  # Calculate direction toward destination
  direction = robot_final_position - robot_position #(a,b)-(c,d)

  # normalize direction
  direction = direction / np.linalg.norm(direction) # (x,y) unit vector

  # robot move
  robot_position = robot_position + step_size * direction # []

  # save new position
  r_history.append(robot_position.copy())

# Convert trajectory into an array

robot_position = robot_final_position.copy()
r_history.append(robot_position.copy())


