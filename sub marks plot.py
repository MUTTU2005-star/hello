import matplotlib.pyplot as plt
sub = ['Chemistry','Maths','SST','Physics']
Marks = [66,55,58,59]
plt.figure(figsize=(8,6))
plt.bar(sub,Marks,color=['blue','green','red','orange'],label='Marks')
plt.title('student Marks in different Subject')
plt.xlabel('Subject')
plt.ylabel('Marks')
plt.legend()
plt.show()
