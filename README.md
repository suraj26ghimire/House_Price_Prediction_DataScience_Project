House Price Prediction Using Machine Learning

Project Overview
This project uses machine learning to estimate house prices from
property details such as area, bedrooms, bathrooms, age, location,
furnishing status, property type, parking spaces, garden availability,
and distance from the city centre.

A Streamlit web application allows users to enter property information
and receive an estimated house price.
Project Objectives
- Understand and analyze house-price data.
- Clean and prepare the dataset.
- Perform Exploratory Data Analysis (EDA).
- Create useful features for prediction.
- Train and compare machine learning models.
- Build a Streamlit application for house-price prediction.
Dataset
The project uses house_price_prediction.csv.

The original dataset contained 7,045 records and 13 columns. After
removing duplicate records, 7,001 records remained.
Data Cleaning and EDA
The project included: - Checking and handling missing values. - Filling
missing numerical values with the median. - Filling missing categorical
values with the mode. - Removing duplicate records. - Cleaning
inconsistent categorical values. - Exploring distributions and
relationships using visualizations. - Checking potential outliers.
Feature Engineering and Preprocessing
Three additional features were created: - Total Room: Bedrooms plus
bathrooms. - Area Per Bedroom: Area divided by the number of
bedrooms. - Bathrooms per Bedroom: Bathrooms divided by the number
of bedrooms.

Categorical features were transformed using Label Encoding. Numerical
features were scaled using StandardScaler.
Machine Learning Models
The following models were trained and evaluated: - Linear Regression -
Random Forest Regressor

Random Forest hyperparameters were tuned using RandomizedSearchCV.

Best Random Forest parameters: - Number of estimators: 200 - Maximum
depth: 20 - Minimum samples split: 5 - Minimum samples leaf: 2

Model Evaluation
  Metric       Linear Regression   Tuned Random Forest
  MAE                  30,098.82             27,976.06
MSE           2,010,378,750.94      1,602,236,828.16
RMSE                 44,837.25             40,027.95
R² Score                0.8943                0.9158

The tuned Random Forest achieved better results than Linear Regression
on these test-set metrics and was selected for the Streamlit
application.
Streamlit Application
The Streamlit application collects property details from users and uses
the saved model and preprocessing objects to estimate the house price.
Technologies Used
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
  
Project Folder Structure
The project files are stored together in one folder:
'''DataScience Project/
├── app.py
├── house_price_model.pkl
├── house_price_prediction.csv
├── HousePricePredicition.ipynb
├── requirements.txt
└── README.md,,,
Running the Application
Open a terminal in the project folder and start the Streamlit
application using the project's app.py file. The application will
provide a local web address that can be opened in a browser.
Conclusion
This project demonstrates a machine learning workflow, from data
cleaning and exploratory analysis to model training, evaluation, and a
Streamlit prediction application. It provided practical experience in
data science and machine learning.
