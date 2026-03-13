import numpy as np
import matplotlib.pyplot as plt

# Adjustable parameters
mass = 0.5          # kg
thrust = 3          # Newtons
burn_time = 3       # seconds
g = 9.81
dt = 0.01

t = 0
v = 0
h = 0
time_data = []
height_data = []

while True:
    if t < burn_time:
        a = thrust / mass - g
    else:
        a = -g
    v += a * dt
    h += v * dt
    if h < 0:
        break
    t += dt
    time_data.append(t)
    height_data.append(h)

max_altitude = max(height_data)
print(f"Maximum altitude: {max_altitude:.2f} meters")

plt.figure(figsize=(8,6))
plt.plot(time_data, height_data, label=f"Mass={mass} kg, Thrust={thrust} N, Burn={burn_time}s")
plt.title("Rocket Flight Simulation")
plt.xlabel("Time (s)")
plt.ylabel("Altitude (m)")
plt.grid(True)
plt.legend()
plt.savefig(f"rocket_plot_mass{mass}_thrust{thrust}_burn{burn_time}.png")
plt.show()