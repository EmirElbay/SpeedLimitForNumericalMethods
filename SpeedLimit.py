import math
import matplotlib.pyplot as plt

def speed_limit(time, mass):
    # Constants
    g = 9.8
    c = 12.5

    V = (g * mass * (1 - math.exp(-c * time / mass))) / c # return e to the power of -c * time / mass, 
    #then subtract from 1, multiply by g * mass, and divide
    return V

# Example usage
print("Time (s) | Speed (m/s)")
print("- - - - - - - - - - - - - - - - - - - -")
for time in range(0, 65, 3):
    print(f"{time:8} | {speed_limit(time, 68.1):.2f}") # .2f for 2 decimal places

# Create graph
times = list(range(0, 65))
speeds = [speed_limit(t, 68.1) for t in times]

plt.figure(figsize=(10, 6))
plt.plot(times, speeds, linewidth=2, color='blue')
plt.xlabel('Zaman (s)', fontsize=12)
plt.ylabel('Hız (m/s)', fontsize=12)
plt.title('Hız Sınırı Grafiği', fontsize=14)
plt.scatter(times, speeds, color='red', s=30)
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig('speed_limit_graph.png')
print("Grafik 'speed_limit_graph.png' olarak kaydedildi.")
