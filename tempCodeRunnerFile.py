import pandas as pd

section_A = pd.DataFrame({
    "Name": ["Aroma", "Kiran", "Rayan", "Rohan", "Amit",
             "Yash", "Mona", "Kartik", "Kavita", "Pooja"],

    "Percentage": [79.5, 29.0, 90.5, None, 32.0,
                   65.0, 56.0, None, 29.0, 89.0],

    "Qualify": ["yes", "no", "yes", "no", "no",
                "yes", "yes", None, "no", None]
})

print(section_A)

# another dataframe 

section_B = pd.DataFrame({
    "Name": ["Parveen", "Ahil", "Shaila", "Shruti", "Mark"],

    "Percentage": [89.5, 92.0, 90.5, 91.5, 90.0],

    "Qualify": ["yes", "yes", "yes", "yes", "yes"]
})

print(section_B)

# next part e is about merging the 2 dataframes 

combined = pd.concat([section_A, section_B], ignore_index=True)
print(combined)