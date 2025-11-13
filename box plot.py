import matplotlib.pyplot as plt
import seaborn as sns
b1 = [58,68,78,67,58,53,53,90,81,77,63,75,71,42,90]
plt.figure(figsize=(10,6))
sns.boxplot(data=b1)
plt.title("Box Plot of Student Marks")
plt.ylabel("Marks")
plt.show()
