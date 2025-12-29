import matplotlib.pyplot as plt
import numpy as np

car_companines = np.array(["GTR","FIAT","HONDA","FERRARI","BMW","PORSCHE"])
moneygainedmmmm = np.array([58000,68053,78850,55850,35800,88051])

plt.figure()
plt.plot(car_companines, moneygainedmmmm, marker='o', linestyle='--', color='black')
plt.title("Car company Sales Report")
plt.ylabel("Money Gained")
plt.xlabel("All Car Companies")
plt.show()

plt.figure()
plt.bar(car_companines, moneygainedmmmm)
plt.title("Car company Sales Report")
plt.ylabel("Money Gained")
plt.xlabel("All Car Companies")
plt.show()