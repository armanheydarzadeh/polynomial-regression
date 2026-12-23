# polynomial-regression
Polynomial Regression – Ice Cream Sales Prediction

Project Overview

This project implements a Polynomial Regression model to analyze and predict ice cream sales based on environmental temperature.

The primary objective is to investigate the relationship between temperature and ice cream sales and demonstrate how polynomial regression can capture nonlinear patterns in real-world datasets.

Technologies & Libraries

- Python: Core programming language.
- NumPy: Numerical computations and array operations.
- Pandas: Data loading, preprocessing, and manipulation.
- Matplotlib: Data visualization and plotting regression curves.
- Scikit-learn: Machine learning model implementation and polynomial feature transformation.

Methodology

The project follows these steps:

1. Data Loading: Importing the ice cream sales dataset from a CSV file using Pandas.
2. Data Preprocessing: Selecting temperature and ice cream sales as input and target variables.
3. Dataset Splitting: Randomly dividing the dataset into training and testing subsets.
4. Feature Engineering: Applying PolynomialFeatures with degree 2 to transform the original input features into polynomial features.
5. Model Training: Training a Linear Regression model on the transformed training dataset.
6. Visualization: Plotting the original observations and the fitted polynomial regression curve to analyze the relationship between temperature and sales.

Machine Learning Approach

The project uses Polynomial Regression with a second-degree polynomial to capture nonlinear relationships between independent and dependent variables.

Although the model is implemented using Linear Regression, polynomial feature transformation enables it to learn a nonlinear curve.

Learning Objectives

- Understanding Polynomial Regression.
- Exploring nonlinear relationships in datasets.
- Learning feature engineering techniques.
- Practicing training and testing dataset separation.
- Working with Scikit-learn preprocessing tools.
- Visualizing machine learning models and their predictions.

Conclusion

This project provides practical experience in implementing polynomial regression and demonstrates how machine learning techniques can be applied to analyze real-world data and model nonlinear relationships.

