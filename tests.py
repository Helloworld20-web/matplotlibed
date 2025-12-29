import matplotlib.pyplot as plt
import numpy as np

tests = np.array([1,2,3,4,5,6,7,8,9])
performance = np.array([85,75,95,50,80,40,90,np.nan,80])

plt.plot(tests, performance, marker='o')
plt.xlabel("Performance")
plt.ylabel("Tests")
plt.show()