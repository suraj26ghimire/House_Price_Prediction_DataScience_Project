<<<<<<< HEAD
# House_Price_Prediction_DataScience_Project
House Price Prediction

=======
House Price Prediction
>>>>>>> a73e3a9 (Adding the machine learning model)
Project Overview
This project predicts house prices using machine learning. It analyzes
property details and estimates a house's price through a Streamlit web
application.
<<<<<<< HEAD

Objectives

=======
Objectives
>>>>>>> a73e3a9 (Adding the machine learning model)
- Explore and understand the house-price dataset.
- Clean missing and duplicate data.
- Perform exploratory data analysis (EDA).
- Prepare features for machine learning.
- Train and compare prediction models.
- Build an application that predicts house prices.
<<<<<<< HEAD
  
=======
>>>>>>> a73e3a9 (Adding the machine learning model)
Dataset
The original dataset contains 7,045 records and 13 columns. After
removing duplicate rows, 7,001 records remained.

The dataset includes property details such as area, bedrooms, bathrooms,
age, location, furnishing status, property type, parking spaces, garden
availability, distance from the city centre, and price.
Data Preparation and EDA
The project includes: - Checking and handling missing values. - Removing
duplicate rows. - Cleaning inconsistent category names. - Exploring
numerical and categorical features. - Visualizing data distributions and
relationships. - Checking for outliers.

Missing numerical values were filled using the median, while missing
categorical values were filled using the mode.
Feature Engineering
Three additional features were created: - Total Room: bedrooms plus
bathrooms. - Area Per Bedroom: area divided by the number of bedrooms. -
Bathrooms per Bedroom: bathrooms divided by the number of bedrooms.

Categorical features were label encoded, and numerical features were
scaled.
Machine Learning Models
Two models were trained and evaluated: - Linear Regression - Random
Forest Regressor

<<<<<<< HEAD

=======
>>>>>>> a73e3a9 (Adding the machine learning model)
Random Forest hyperparameters were also tuned using Randomized Search
with cross-validation.
Model Evaluation
  Metric       Linear Regression   Tuned Random Forest
  MAE                  30,098.82             27,976.06
MSE           2,010,378,750.94      1,602,236,828.16
RMSE                 44,837.25             40,027.95
R² Score                0.8943                0.9158

The tuned Random Forest model was selected for the Streamlit
application. It achieved an R² score of approximately 0.916 on the test
data.
Streamlit Application
The application allows users to enter property details and receive an
estimated house price. The trained model and preprocessing information
are saved and reused by the application.
Technologies Used
- Python
- Jupyter Notebook
- Pandas and NumPy
- Matplotlib and Seaborn
- Scikit-learn
- Joblib
- Streamlit
Project Files
The project includes the data-analysis notebook, Streamlit application,
saved model file, dependency information, and this README document.
Conclusion
This project provided practical experience in data cleaning, exploratory
data analysis, feature engineering, model training, model evaluation,
and deploying a machine-learning application. The final application
demonstrates how machine learning can be used to estimate house prices
from property information.
Future Improvements
- Collect more recent and diverse property data.
- Explore additional features that may affect house prices.
- Test other machine-learning models.
- Improve the application's design and usability.
<<<<<<< HEAD
- Monitor prediction quality using new data.
=======
- Monitor prediction quality using new data.
>>>>>>> a73e3a9 (Adding the machine learning model)
