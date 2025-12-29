import pandas as pd
import matplotlib.pyplot as plt

csvedforthesecondtime = pd.read_csv("student_data.csv")

csvedforthesecondtime.plot(y=['health','absences'], figsize=(9,3))
plt.title("Correlation between Health Problems and Absences")
plt.xlabel("Health problems and Absences")
plt.ylabel("All the students")
plt.show()