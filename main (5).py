#1
import seaborn as sns
titanic=sns.load_dataset("titanic")
print("Mean of the age:",titanic['age'].mean())
print("Median of the age:",titanic['age'].median())
print("Mode of the age:",titanic['age'].mode())
print("IQR:",titanic['age'].quantile(0.75)-titanic['age'].quantile(0.25))
#2
import numpy  as np 
import matplotlib.pyplot as plt 
rolls = np.random.randint(1,7,1000)
plt.hist(rolls,bins=np.arange(1,8))
plt.xlabel("Dice face")
plt.ylabel("Frequency")
plt.title("Histogram of dice rolls")
plt.show()
#3
import numpy as np 
import matplotlib.pyplot as plt 
samples = np.random.binomial(20,0.5,1000)
plt.hist(samples,bins=20)
plt.show()
#4
import matplotlib.pyplot as plt 
import pandas as pd
iris=pd.read_csv("iris.csv")
print(iris['sepal_length'])
plt.hist(iris['sepal_length'],bins=10,rwidth=0.9)
plt.xlabel("sepal length")
plt.ylabel("frequency")
plt.title("sepal length distribution")
plt.show()

from scipy.stats import skew,kurtosis 
sepal_length = iris['sepal_length'].dropna()
print("skewness:",skew(sepal_length))
print("kurtosis:",kurtosis(sepal_length))







