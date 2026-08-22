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