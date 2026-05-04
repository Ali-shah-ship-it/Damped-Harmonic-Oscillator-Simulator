import numpy as np
import matplotlib.pyplot as plt

m = 1.0
k = 1.0
b = 0.2

t = np.linspace(0, 20, 500)

omega0 = np.sqrt(k/m)
gamma = b/(2*m)

if gamma < omega0:
    omega_d = np.sqrt(omega0**2 - gamma**2)
    x = np.exp(-gamma*t) * np.cos(omega_d*t)
    case = "Underdamped"
elif gamma == omega0:
    x = np.exp(-gamma*t) * (1 + t)
    case = "Critical"
else:
    omega_d = np.sqrt(gamma**2 - omega0**2)
    x = np.exp(-gamma*t) * np.cosh(omega_d*t)
    case = "Overdamped"

plt.plot(t, x)
plt.title(f"{case} Motion")
plt.xlabel("Time")
plt.ylabel("Displacement")
plt.grid()

plt.savefig("images/output.png")
plt.show()