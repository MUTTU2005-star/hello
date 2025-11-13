import matplotlib.pyplot as plt
import math
import numpy as np
input=[30,36,47,50,52,52,56,60,63,70,70,110]
mean=np.mean(input)
std=np.std(input)
var=std*std
print("MEAN = ",mean)
print("VARIENCE = ",var)
print("STD DEVIATION = ",std)
plt1.boxplot(input)
plt1.show()
plt1.hist(input)
plt1.show()
