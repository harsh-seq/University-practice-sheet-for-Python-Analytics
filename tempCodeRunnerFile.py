import pandas as pd

temperature = pd.Series(
    [25,40,18,27,32,39,28],
    index = ['Monday','Tuesday','Wednesday','Thursday','Friday','Saturday','Sunday']

)

print(temperature)

print("Temperature on 4th day:",temperature.iloc[3])
print("Temperature on Friday:",temperature.loc['Tuesday'])

# .iloc[]       → position
# ["label"]     → label