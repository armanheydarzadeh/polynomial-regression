import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import pylab as pl
from sklearn.preprocessing import PolynomialFeatures
from sklearn import linear_model
from sklearn.metrics import r2_score

df = pd.read_csv("Ice_cream selling data.csv")
cdf = df[['Temperature (°C)', 'Ice Cream Sales (units)']]


msk = np.random.rand(len(cdf)) < 0.8
train = cdf[msk]
test = cdf[~msk]



train_x = np.array(train[['Temperature (°C)']])
train_y = np.array(train[['Ice Cream Sales (units)']])

test_x = np.array(test[['Temperature (°C)']])
test_y = np.array(test[['Ice Cream Sales (units)']])

poly = PolynomialFeatures(degree = 2)
train_x_poly = poly.fit_transform(train_x)




clf = linear_model.LinearRegression()
train_y_ = clf.fit(train_x_poly , train_y)


plt.scatter(train["Temperature (°C)"] , train["Ice Cream Sales (units)"] , color = "red")
XX = np.arange(-10.0 , 10.0 , 0.1)
YY = clf.intercept_[0] + clf.coef_[0][1]*XX + clf.coef_[0][2]*np.power(XX , 2)
plt.plot(XX , YY , "-r")
plt.xlabel("Temperature (°C)")
plt.ylabel("Ice Cream Sales (units)")




test_x_poly = poly.fit_transform(test_x)
test_y_ = clf.predict(test_x_poly)
print("R2-score : %.2f" % r2_score(test_y , test_y_))