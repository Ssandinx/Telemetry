
import pandas as pd
import matplotlib.pyplot as plt

# Load recorded sensor data
data = pd.read_csv("data.csv")

# Convert milliseconds to seconds
time = data["time_ms"] / 1000

# Create acceleration plots
plt.figure(figsize=(10, 5))

plt.plot(time, data["ax_g"], label="X Acceleration")
plt.plot(time, data["ay_g"], label="Y Acceleration")
plt.plot(time, data["az_g"], label="Z Acceleration")

plt.title("Robotics Accelerometer Data")
plt.xlabel("Time (seconds)")
plt.ylabel("Acceleration (g)")
plt.legend()
plt.grid()
plt.tight_layout()
plt.show()

# Create gyroscope plots
plt.figure(figsize=(10, 5))

plt.plot(time, data["gx_dps"], label="X Rotation")
plt.plot(time, data["gy_dps"], label="Y Rotation")
plt.plot(time, data["gz_dps"], label="Z Rotation")

plt.title("Robotics Gyroscope Data")
plt.xlabel("Time (seconds)")
plt.ylabel("Angular Velocity (degrees/second)")
plt.legend()
plt.grid()
plt.tight_layout()
plt.show()
