import seaborn as sns
from sklearn.linear_model import LinearRegression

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