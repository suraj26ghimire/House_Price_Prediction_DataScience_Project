# House Price Prediction Using Machine Learning

## 1. Project Overview

House Price Prediction is a machine learning project that estimates property prices based on different housing features such as area, bedrooms, bathrooms, location, property type, furnishing status, and other facilities.

The project uses machine learning algorithms to analyze property data and predict house prices. A Streamlit web application is also developed to allow users to enter property details and receive predicted prices.

## 2. Project Objectives

- Analyze and understand the house-price dataset.
- Perform data cleaning and preprocessing.
- Conduct Exploratory Data Analysis (EDA).
- Identify important features affecting house prices.
- Develop machine learning prediction models.
- Compare and evaluate model performance.
- Build a user-friendly Streamlit application.

## 3. Dataset Description

The project uses a house-price dataset containing 7,045 original records and 13 columns.

After removing duplicate records, 7,001 records remained.

The dataset includes the following features:

- House ID
- Property Code
- Area (Square Feet)
- Bedrooms
- Bathrooms
- Age of House
- Location
- Furnishing Status
- Property Type
- Parking Spaces
- Garden Availability
- Distance to City Center
- Price

## 4. Data Cleaning and Exploratory Data Analysis

The following activities were performed:

- Checked and handled missing values.
- Filled numerical missing values using the median.
- Filled categorical missing values using the mode.
- Identified and removed duplicate records.
- Cleaned inconsistent categorical values.
- Analyzed numerical and categorical features.
- Created histograms, count plots, and boxplots.
- Analyzed correlations using a heatmap.
- Identified potential outliers.

## 5. Feature Engineering and Preprocessing

Three additional features were created:

- Total Room
- Area Per Bedroom
- Bathrooms per Bedroom

Categorical features were transformed using Label Encoding, while numerical features were standardized using StandardScaler.

## 6. Machine Learning Models

Two machine learning algorithms were implemented:

**Linear Regression:** Used as the baseline model for house-price prediction.

**Random Forest Regressor:** Used to predict house prices by learning relationships between multiple property features.

Hyperparameter tuning was performed using RandomizedSearchCV.

### Best Random Forest Parameters

- Number of Estimators: 200
- Maximum Depth: 20
- Minimum Samples Split: 5
- Minimum Samples Leaf: 2

## 7. Model Evaluation

The models were evaluated using MAE, MSE, RMSE, and R² Score.

| Evaluation Metric | Linear Regression | Tuned Random Forest |
|---|---:|---:|
| MAE | 30,098.82 | 27,976.06 |
| MSE | 2,010,378,750.94 | 1,602,236,828.16 |
| RMSE | 44,837.25 | 40,027.95 |
| R² Score | 0.8943 | 0.9158 |

The tuned Random Forest model performed better than Linear Regression across all four test-set evaluation metrics.

It achieved an R² score of approximately 91.58% and was selected for the Streamlit application.

## 8. Feature Importance Analysis

Feature importance was analyzed using the Random Forest model.

The analysis identified Area_Sqft and Total Room as the two most influential features in the trained model.

A horizontal bar chart was created to visualize and compare the importance of the features.

## 9. Streamlit Web Application

A web application was developed using Streamlit.

Users can:

- Enter property details.
- Select property location.
- Select furnishing status and property type.
- Enter bedrooms, bathrooms, and other property information.
- Generate an estimated house price.

The saved Random Forest model and preprocessing objects are used to generate predictions.

## 10. Technologies Used

- Python
- Jupyter Notebook
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Joblib
- Streamlit
- Git and GitHub

## 11. Project Folder Structure

The project contains the following files:

**DataScience Project/**
- app.py — Streamlit application.
- house_price_model.pkl — Saved machine learning model and preprocessing objects.
- house_price_prediction.csv — House-price dataset.
- HousePricePredicition.ipynb — Jupyter Notebook containing data analysis and model development.
- requirements.txt — Project dependencies.
- README.md — Project documentation.

## 12. Conclusion

This project demonstrates how machine learning can be applied to house-price prediction.

The project covers the complete data science workflow, including data cleaning, exploratory data analysis, feature engineering, model training, model evaluation, and application development.

Among the evaluated models, the tuned Random Forest achieved the best test-set results compared with Linear Regression.

The Streamlit application provides an interactive way to estimate house prices using property information.



**Project:** House Price Prediction Using Machine Learning

**Developed using Python and Streamlit.**
