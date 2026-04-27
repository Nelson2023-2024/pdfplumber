import pandas as pd

# Creating a Series from a list
s = pd.Series([1, 2, 3, 4, 5, 6])
# print(s)


data = {
    'Name': ['Alice', 'Bob', 'Charlie'],
    'Age': [25, 30, 35],
    'City': ['New York', 'Paris', 'London']
}

df = pd.DataFrame(data)
# print(df)
print(df)

