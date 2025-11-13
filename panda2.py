import pandas as pd
data = {
       'Name': ['Alice','Bob','Charlie','David'],
       'Age': [25,30,35,40],
       'city': ['New york','Los Angeles','chicago','houston']
       }
df = pd.DataFrame(data)
print("Original DataFrames:")
print(df)

print("\nNames:")
print(df['Name'])

print("\nPeople older than 30:")
print(df[df['Age'] > 30])

df['Salary'] = [50000,60000,70000,80000]
print("\nDataFrame with Salary column:")
print(df)

df.to_csv('people.csv',index=false)
