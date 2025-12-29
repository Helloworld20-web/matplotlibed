import matplotlib.pyplot as plt
import numpy as np

days = np.array(["Day1","Day2","Day3","Day4","Day5","Day6","Day7","Day8","Day9"])
moneygainedmmmm = np.array([500,468,503,435,398,558,329,260,80])

plt.plot(days, moneygainedmmmm, marker='o', linestyle='--', color='black')
plt.ylabel("Money Gained")
plt.show()