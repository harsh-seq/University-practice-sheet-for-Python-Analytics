print("hello world myself harshit")

if 10>5:
    print("10 is greater than 5")

for i in range(5):
    print(i)        


## for practice q3 is about importing a module named math for calculations here 


import math
from time import time

x1 = float(input("Enter the first number x1: "))
y1 = float(input("Enter the first number y1: "))
x2 = float(input("Enter the second number x2:"))
y2 = float(input("Enter the second number y2: "))

distance = math.sqrt((x2-x1)**2 + (y2-y1)**2)
print("The distance between the 2 points is:",)


import math
x1 = float(input("Enter the first number x1: "))
y1 = float(input("Enter the first number y1: "))

sum = x1 + y1
print("The sum of the two numbers is:", sum)


for i in range(2,11):
    print("1",i,"=",1/i)


number = int(input("Enter a number:"))

while number > 0:
    print(number)
    number = number - 1


# program to print find the sum of even Fibonacci numbers up to a given limit not exceeding 4 million 

a = 1
b = 2

sum = 2
while True:
    c = a + b
    if c > 4000000:
        break
    if c % 2 == 0:
        sum += c
    a = b
    b = c

print("sum",sum)   


## Dictionary of Birthdays split and join method to get the month and day from the date string

birthdays = {
    "Harshit": "1999-01-01",
    "Alice": "2000-05-15",
    "Bob": "1998-12-25"
}

name = input("Enter a name:")

if name in birthdays:
    print("Birhtday:",birthdays[name])

else:
    print("Name not found in the dictionary.")    

## zip dict 

students = ["Alice", "Bob", "Charlie"]
marks = [85, 92, 78]

student_marks = dict(zip(students,marks))

print(student_marks)


## file handling 

# count character frequency in a file 

with open("sample.txt","r")as file:
    text = file.read()

frequency = {}

for char in text:
    if char in frequency:
        frequency[char] +=1
    else: 
        frequency[char] =1

print("Character frequency:")        
print(frequency)

## order reversal 

with open ("sample.txt","r")as file:

    for line in file:
        line = line.strip() # remove newline character(\n)
        print(line[::-1]) # reverse and print the line

## why strip 
# ans - To remove newline (\n) and other unwanted
#  whitespace from the beginning and end of the line



## q16 

# program to count characters ,words and lines in a file

# file handling process

with open ("sample.txt","r")as file:
    text = file.read()

characters = len(text)

words = len(text.split())

lines = len(text.splitlines())

print("Number of characters:",characters)
print("Number of words:",words)
print("Number of lines:",lines)

# | Method         | Purpose                       |
# | -------------- | ----------------------------- |
# | `split()`      | Break text into words         |
# | `join()`       | Combine strings               |
# | `strip()`      | Remove surrounding whitespace |
# | `splitlines()` | Break text into lines         |
# | `[::-1]`       | Reverse a string              |
# | `len()`        | Count elements                |



## q16 

import math

def ball_collide(ball1, ball2):

    x1, y1, r1 = ball1
    x2, y2, r2 = ball2

    distance = math.sqrt((x2 - x1)**2 + (y2 - y1)**2)

    return distance <= (r1 + r2)


ball1 = (2, 3, 4)
ball2 = (7, 5, 3)

print(ball_collide(ball1, ball2))


## mean mode median 

import statistics 

numbers = [12,15,22,43,54,65,76,87,98]

print("Mean:",statistics.mean(numbers))
print("Median:",statistics.median(numbers))
print("Mode:",statistics.mode(numbers))  # Note: This will raise an error if there

# Q1. What is mean?

# Average of all values.

# Q2. What is median?

# The middle value after sorting.

# Q3. What is mode?

# The most frequently occurring value.

#------

def naraly_equal(a,b):
    if len(a) != len(b):
        return False  ## != means not equal 

    count = 0 

    for i in range(len(a)):
        if a[i] != b[i]:
            count +=1

            return count ==1


 ##

def dups(numbers):
    seen = set()
    duplicates = set()

    for num in numbers:

        if num in seen:
            duplicates.add(num)
        else:
            seen.add(num)

    return list(duplicates)

numbers = [1, 2, 3, 4, 5, 2, 3, 6, 7, 8, 1]

print("Duplicate numbers:", dups(numbers))







## =========================================================================================================






## ANALYTICS /COMPUTATION USING PYTHON 

# Q1 IS about a list and avg of 10 but without manual so we will run a loop 

ages = []

for i in range(10):
    age = int(input("Enter age:"))
    ages.append(age)

    total = 0 

for age in ages:
    total = total + age 

average = total /10

print("Average age:",average)

# q1b list and dictionary to store the name and age of 10 people and then calculate the average age

fruits = ["Apple","Mango","Peach","Banana"]
prices = [100,80,150,70]

fruit_prices = {}

for i in range(4):
    fruit_prices[fruits[i]] = prices[i]

print(fruit_prices)    

## numpy arrays

import numpy as np
import time 

my_list = list(range(10000000))
my_array = np.arange(10000000)

print(len(my_list))
print(my_array.size)

# just to check the time code - no need to memorize this 

# Python list
start = time.time()

total = 0
for x in my_list:
    total += x

list_time = time.time() - start


# NumPy array
start = time.time()

total = np.sum(my_array)

numpy_time = time.time() - start


print("List time:", list_time)
print("NumPy time:", numpy_time)

##  q2 array reshaping 

import numpy as np 
arr = np.arange(50,100,5)
print(arr)

arr = arr.reshape(5,2)
print(arr)

arr = arr.reshape(10,1)
print(arr)

# 3b

import numpy as np
arr = np.random.randint(1,101,10)
print(arr)

# 1 → starting value
# 101 → upper limit not included
# 10 → generate 10 numbers

print("Minimum:",np.min(arr))
print("Maximum:",np.max(arr))
print("Mean:",np.mean(arr))
print("Median:",np.median(arr))
print("Standard Deviation:",np.std(arr))

unique = np.unique(arr)
print("Unique values:",unique)


## 3c - 2d array 

import numpy as np 

a = np.array([[1,4],
              [9,16]])

b = np.array([[4,6],
              [7,9]])

result = a+b
print("Result of addition:")
print(result)

sqrt_result = np.sqrt(result)

print("Square root:")
print(sqrt_result)


## 3d play with arrays 

import numpy as np 
intArray = np.array([
    [34,43,73],
    [82,22,12],
    [53,94,66]
])



# q3di dlt the 2 column of the array 
# so we have to dlt the index 1 of the array , index0 = 1 coulumn , index 1 = second coulumn , index 2 = third column
# axis = 0 rows 
# axis = 1 columns 

result =np.delete(intArray,1,axis=1)
print(result)

# sort the array by 2 row 

order = np.argsort(intArray[1,:])
# intArray[1, :] means: second row + all column
# so argsort() gives the indices that would sort the second row.
# 12 is on index 2 , 22 is on index 1 , 82 is on index 0 

# now re arrange the columns 

result = intArray[:,order]
print(result)

# II. Sort the array by the second row
#
# Original array:
#
#          Col 0   Col 1   Col 2
#            ↓       ↓       ↓
# Row 0     34      43      73
# Row 1     82      22      12   ← second row (used for sorting)
# Row 2     53      94      66
#
# Step 1: Take only the second row:
# [82, 22, 12]
#
# Step 2: Sort this row:
# [12, 22, 82]
#
# Their original column positions are:
# 12 → Col 2
# 22 → Col 1
# 82 → Col 0
#
# Therefore, the required column order is:
# [2, 1, 0]
#
# IMPORTANT:
# We are NOT sorting all rows separately.
# The second row only tells us the order in which
# the COLUMNS should be rearranged.
#
# Original columns:
#
# Col 0       Col 1       Col 2
#  34          43          73
#  82          22          12
#  53          94          66
#
# Rearrange columns as: Col 2 → Col 1 → Col 0
#
# Result:
#
#  73          43          34
#  12          22          82
#  66          94          53
#
# So the whole array changes because the ENTIRE columns
# move together with all their values.

# 2 row,column bola gya h to means index value 1 || 3row, column bola gya h to index value 2

##### Q3 III PART SORT THE ARRAY BY THE SECOND COLUMN

# so 2 column means index 1 , so we will use argsort() on the second column to get the order of rows based on that column.
import numpy as np 

intArray = np.array([
    [34, 43, 73],
    [82, 22, 12],
    [53, 94, 66]
])

# III. Sort the array by the second column
#
# Original:
#
#          Col 0   Col 1   Col 2
#            ↓       ↓       ↓
# Row 0     34      43      73
# Row 1     82      22      12
# Row 2     53      94      66
#
# Second column = [43, 22, 94]
#
# Sorted second column = [22, 43, 94]
#
# Their row positions are:
# 22 → Row index 1
# 43 → Row index 0
# 94 → Row index 2
#
# Therefore row order = [1, 0, 2]
#
# Here, the SECOND COLUMN decides the order,
# so the ENTIRE ROWS are rearranged.

order = np.argsort(intArray[:, 1])
result = intArray[order]

print(result)

# Sort by SECOND ROW
#         ↓
# Row decides order
#         ↓
# COLUMNS move


# Sort by SECOND COLUMN
#         ↓
# Column decides order
#         ↓
# ROWS move

####### 3 iv part find row wise maximum element 

import numpy as np

intArray = np.array([
    [34, 43, 73],
    [82, 22, 12],
    [53, 94, 66]
])

row_max = np.max(intArray,axis = 1)
print(row_max)

# axis=0 → move DOWN the rows → work column-wise = so axis= 0 columns
# axis=1 → move ACROSS the columns → work row-wise = so axis=1 rows

##### 3 v part find column wise maximum element 

import numpy as np 

intArray = np.array([
    [34, 43, 73],
    [82, 22, 12],
    [53, 94, 66]
])

col_max = np.max(intArray,axis=0)
print(col_max)

### v part swap the first 2 columns 

import numpy as np 

intArray = np.array([
    [34, 43, 73],
    [82, 22, 12],
    [53, 94, 66]
])

# Swap the first 2 columns
intArray[:, [0, 1]] = intArray[:, [1, 0]]
print(intArray)

#  syntax : means all rows

# arr[:, 1]   # all rows, column 1
# arr[1, :]   # row 1, all columns

## retreive all the even numbers from the array 

import numpy as np

intArray = np.array([
    [34, 43, 73],
    [82, 22, 12],
    [53, 94, 66]
])

even_numbers = intArray[intArray % 2 == 0]
print(even_numbers)


### q3 create an identity matrix size 5*5 with all diagonal elemenets set to value 5 

import numpy as np 
matrix = np.eye(5) * 5
print(matrix)


###### PANDAS #####

# Q4 pandas series from dictionary 
import pandas as pd

dictionary = {'XII':25, 'XI':30, 'X':50}

series = pd.Series(dictionary)
print(series)

# i sort on index 
print(series.sort_index())

# ii sort on values 
print(series.sort_values())

## series from numpy array and then 10 random values 

import numpy as np
import pandas as pd

arr = np.random.randint(1,101,10)

series = pd.Series(arr)
print(series)

# find max and min value 

max_value = series.max()
print("Maximum value:", max_value)

min_value = series.min()
print("Minimum value:", min_value)

print("Position of maximum:", series.idxmax())
print("Position of minimum:", series.idxmin())

# min()     → smallest value
# idxmin()  → position of smallest value

# max()     → largest value
# idxmax()  → position of largest value

## series of week as index labels and forecast max and min temp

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

### q4 e create the dataframes -2  and then retrieve 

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


# ignore_index=False  → keep old indexes
# ignore_index=True   → throw away old indexes + make new 0,1,2,3...

## q 4 f to filter students with marks above 80 and all 

result = combined[combined["Percentage"] > 80]

print(result)

############# seaborn pandas questions ########### 

##  perform the penguins dataset of seaborn library and then perform the following operations on it.

import pandas as pd 
import seaborn as sns

penguins = sns.load_dataset("penguins")
sns.load_dataset("penguins")

print(penguins.head())

## loading the dataset done now the list no. of observatiosn /records of datframe 

print("Number of observations:",penguins.shape[0])
print("Number of attributes:",penguins.shape[1])

# shape[0] → number of rows
# shape[1] → number of columns

# Display attribute/column names
print("Attribute names:")
print(penguins.columns)

# Display row indexes
print("\nRow indexes:")
print(penguins.index)

# Display datatype of each attribute
print("\nData types:")
print(penguins.dtypes)

# \n = newline = press Enter

## d for first and last 5 reecords 

print(penguins.head(5))
print(penguins.tail(5))

# head() beginning & tail - ending 




########## pandas and numpy library questions ###########

# create a dataframe with 6 columns and thirty rows with randomly generated values

import numpy as np 
import pandas as pd

data = np.random.rand(30,6)
df = pd.DataFrame(data)

print(df)

### q6b 

# Q6(b): Replace at least 20 random values with NaN
#
# Our DataFrame has:
# 30 rows × 6 columns = 180 total cells
#
# np.random.choice() selects 20 random cell positions.
# replace=False ensures that the same cell is not selected twice.
#
# The selected position is a single number (0–179).
# We convert it into a row and column:
#
#     row = pos // 6   → gives the row number
#     col = pos % 6    → gives the column number
#
# Example:
#     pos = 23
#     23 // 6 = 3  → row 3
#     23 % 6  = 5  → column 5
#
# Therefore:
#     df.iloc[3, 5] = np.nan
#     → makes the selected cell missing.
#
# Process:
# 180 cells → choose 20 unique random positions
#            → convert position to row + column
#            → replace those cells with NaN

positions = np.random.choice(30 * 6, 20, replace=False)

for pos in positions:
    row = pos // 6
    col = pos % 6
    df.iloc[row, col] = np.nan

print(df)

## asking for number of missing values in each attribute 
missing = df.insult().sum()
print(missing)

# isnull() checks every cell:
#     True  → value is missing
#     False → value is present

# Q6(d): Remove rows having more than 70% missing values
#
# isnull() identifies missing values:
#     True  → missing
#     False → present
#
# mean(axis=1) calculates the proportion of missing
# values in each row.
#
# axis=1 → calculate row-wise.
#
# We keep rows where the missing percentage is
# 70% or less and therefore remove rows with
# more than 70% missing values.

missing_percentage = df.isnull().mean(axis=1)

df = df[missing_percentage <= 0.70]

print(df)

# Q6(e): Normalize attributes to the range 0 to 1
#
# Min-Max normalization:
#
# normalized = (x - min) / (max - min)
#
# df.min() finds the minimum of each column.
# df.max() finds the maximum of each column.
#
# The smallest value becomes 0
# and the largest value becomes 1.
#
# Missing values (NaN) remain missing.

df_normalized = (df - df.min()) / (df.max() - df.min())

print(df_normalized)


#######################################################3


########## iris dataset load ans matplotlib or seaborn for visualization ###########################

from sklearn.datasets import load_iris
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# load iris dataset
iris = load_iris()

# convert the sklearn dataset into a pandas dataframe
df = pd.DataFrame(
    iris.data,
    columns= iris.feature_names
)

print(df.head())

# Scatter plot: petal length vs petal width
sns.scatterplot(
    x=iris.data[:, 2],
    y=iris.data[:, 3],
    hue=iris.target
)

plt.xlabel("Petal Length (cm)")
plt.ylabel("Petal Width (cm)")
plt.title("Petal Length vs Petal Width")
plt.show()

# iris.data[:, 2] → all rows, petal length
# iris.data[:, 3] → all rows, petal width
# scatterplot → relationship between two numerical variables


# Q7(b): Histograms for all four Iris attributes

from sklearn.datasets import load_iris
import matplotlib.pyplot as plt

# Load Iris dataset
iris = load_iris()

# Create four histograms
plt.hist(iris.data[:, 0], bins=10)
plt.xlabel("Sepal Length (cm)")
plt.ylabel("Frequency")
plt.title("Distribution of Sepal Length")
plt.show()

plt.hist(iris.data[:, 1], bins=10)
plt.xlabel("Sepal Width (cm)")
plt.ylabel("Frequency")
plt.title("Distribution of Sepal Width")
plt.show()

plt.hist(iris.data[:, 2], bins=10)
plt.xlabel("Petal Length (cm)")
plt.ylabel("Frequency")
plt.title("Distribution of Petal Length")
plt.show()

plt.hist(iris.data[:, 3], bins=10)
plt.xlabel("Petal Width (cm)")
plt.ylabel("Frequency")
plt.title("Distribution of Petal Width")
plt.show()



# Q7(c): Pie chart showing the frequency count of each flower type
#
# iris.target contains numerical labels:
#     0 → Setosa
#     1 → Versicolor
#     2 → Virginica
#
# np.bincount() counts how many times each label occurs.
#
# Example:
#     [0, 0, 1, 1, 1, 2, 2]
#          ↓
#     [2, 3, 2]
#
# Therefore:
#     counts[0] → number of Setosa flowers
#     counts[1] → number of Versicolor flowers
#     counts[2] → number of Virginica flowers
#
# plt.pie() converts these frequency counts into
# proportional slices of a pie chart.

counts = np.bincount(iris.target)

labels = iris.target_names

plt.pie(
    counts,
    labels=labels,
    autopct="%1.1f%%"
)

plt.title("Frequency of Iris Flower Types")
plt.show()

# Q7(d): Pair plot showing the relationship between
# every pair of Iris attributes
#
# A pair plot automatically compares every numerical
# attribute with every other numerical attribute.
#
# Iris has four attributes:
#     sepal length
#     sepal width
#     petal length
#     petal width
#
# The off-diagonal plots show relationships between
# pairs of attributes.
#
# The diagonal shows the distribution of each
# individual attribute.
#
# hue="species" uses flower species to distinguish
# Setosa, Versicolor and Virginica.
#
# Instead of manually creating many scatter plots,
# pairplot() creates the complete pairwise comparison
# automatically.

df = pd.DataFrame(
    iris.data,
    columns=iris.feature_names
)

# Convert numerical target labels into species names
df["species"] = iris.target_names[iris.target]

sns.pairplot(
    df,
    hue="species"
)

plt.show()


########################### MACHINE LEARNING #############

## Q8 consider mpg dataset of seaborn library and apply linear regression to estimate mpg

import seaborn as sns
from sklearn.linear_model import LogisticRegression
import LinearRegression


## load mpg dataset
mpg = sns.load_dataset("mpg")

# Remove rows with missing values in required columns
data = mpg[["mpg", "weight", "cylinders", "displacement"]].dropna()

# Features
x = data[["weight", "cylinders", "displacement"]]

# target 
y = data["mpg"]


# create linear regression model 
model = LinearRegression()


# train the model 
model.fit(x,y)

# predictions mpg

# predictions = model.predict(x)
# print(predictions)

## this running all predictions with around 390 values 


## hence we creating a single prediction case test value 

new_car = [[3000,6,250]]
prediction = model.predict(new_car)
print(prediction)

# here car with weight = 3000 , cylinders = 6 , displacement = 250 
# predicted mpg  22.48 

# TRAINING
# X + actual y
#      ↓
# model.fit(X, y)
#      ↓
# MODEL LEARNS
#      ↓
# ────────────────────────────
# NEW CAR
# weight = 3000
# cylinders = 6
# displacement = 250
#      ↓
# model.predict(new_car)
#      ↓
# [22.48]
#      ↓
# Predicted MPG ≈ 22.48

#############################################

## q 9 logistic regression predicting a category /class 

import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression



penguins = sns.load_dataset("penguins")
print(penguins.head())

        #         INPUTS (X)
        # ┌─────────────────────────┐
        # │ bill_length_mm          │
        # │ bill_depth_mm           │
        # │ flipper_length_mm       │
        # │ body_mass_g             │
        # └────────────┬────────────┘
        #              ↓
        #      Logistic Regression
        #              ↓
        #         OUTPUT (y)
        # ┌─────────────────────────┐
        # │ Adelie                  │
        # │ Gentoo                  │
        # │ Chinstrap               │
        # └─────────────────────────┘

       
       
       
 # Select required columns and remove rows with missing values

data = penguins[
    [
        "species",
        "bill_length_mm",
        "bill_depth_mm",
        "flipper_length_mm",
        "body_mass_g"
    ]
].dropna()

# X = features/input information
X = data[
    [
        "bill_length_mm",
        "bill_depth_mm",
        "flipper_length_mm",
        "body_mass_g"
    ]
]

# y = target/output we want to predict
y = data["species"]

#                     PENGUINS
#                        │
#               remove missing rows
#                        ↓
#              ┌───────────────────┐
#              │       DATA        │
#              └─────────┬─────────┘
#                        │
#              ┌─────────┴─────────┐
#              ↓                   ↓
#           X = INPUT            y = OUTPUT
#              │                   │
#      ┌───────┴────────┐         │
#      │                │         │
# bill_length       bill_depth    │
# flipper_length    body_mass      │
#      │                          │
#      └──────────┬───────────────┘
#                 ↓
#        Logistic Regression
#                 ↓
#        species prediction
#                 │
#         ┌───────┴────────┐
#         ↓        ↓        ↓
#       Adelie  Gentoo  Chinstrap


from sklearn.model_selection import train_test_split
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

    #              PENGUIN DATASET
    #                    │
    #                    ↓
    #           train_test_split()
    #                    │
    #          ┌─────────┴─────────┐
    #          ↓                   ↓
    #       TRAIN                 TEST
    #        80%                   20%
    #          │                   │
    #   X_train + y_train       X_test + y_test
    #          │                   │
    #          ↓                   │
    #    MODEL LEARNS              │
    #          │                   │
    #          └──────────┐        │
    #                     ↓        │
    #               model.predict()
    #                     ↑        │
    #                     └────────┘
    #                        │
    #                  Prediction
    #                        │
    #                 Compare with
    #                    y_test
    #                        ↓
    #                 How good is it?

    # --------------------------------------------------
# 5. CREATE THE LOGISTIC REGRESSION MODEL
# --------------------------------------------------
#
# Logistic Regression is used here for CLASSIFICATION.
#
# penalty="l2" applies L2 regularization.
#
# Regularization discourages the model from becoming
# unnecessarily complex and helps reduce overfitting.
#
# max_iter=1000 gives the model enough iterations
# to find a solution.

model = LogisticRegression(
    penalty="l2",
    max_iter=1000
)


# Normal learning:
# "Fit the training data."

# L2 regularization:
# "Fit the training data,
# but don't make the model unnecessarily extreme."

# --------------------------------------------------
# 6. TRAIN THE MODEL
# --------------------------------------------------
#
# fit() means:
#     "Learn the relationship between the features
#      and the known species from the training data."

model.fit(X_train, y_train)


# --------------------------------------------------
# 7. MAKE PREDICTIONS
# --------------------------------------------------
#
# We now give the model the TEST FEATURES,
# which it did not use during training.
#
# It predicts the species for each test penguin.

predictions = model.predict(X_test)

print("Predicted species:")
print(predictions)


# --------------------------------------------------
# 8. COMPARE WITH THE ACTUAL SPECIES
# --------------------------------------------------
#
# y_test contains the real species of those
# test penguins.
#
# predictions contains what the model predicted.
#
# Comparing these tells us how well the model works.

print("\nActual species:")
print(y_test.values)

print("\nPredicted species:")
print(predictions)

# Q8:
# X → Linear Regression → 22.48 MPG
#                     ↑
#               numerical output


# Q9:
# X → Logistic Regression → "Gentoo"
#                          ↑
#                     class output


### for checking the model accuracy 

from sklearn.metrics import accuracy_score
accuracy = accuracy_score(y_test,predictions)

print("Accuracy:",accuracy)