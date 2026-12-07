
import streamlit as st
import pandas as pd
import joblib

# Page configuration
st.set_page_config(
    page_title="House Price Prediction",
    page_icon="🏠",
    layout="centered"
)

# Load saved model and preprocessing objects
artifacts = joblib.load("house_price_model.pkl")

model = artifacts["model"]
label_encoders = artifacts["label_encoders"]
scaler = artifacts["scaler"]
numerical_features = artifacts["numerical_features"]
feature_columns = artifacts["feature_columns"]

# Application title
st.title("🏠 House Price Prediction")
st.write("Enter your house details to predict its price.")

# Input form
with st.form("house_prediction_form"):

    st.header("Enter House Details")

    area = st.number_input(
        "Area (Square Feet)",
        min_value=1.0,
        value=1000.0
    )

    bedrooms = st.number_input(
        "Number of Bedrooms",
        min_value=1,
        max_value=20,
        value=3
    )

    bathrooms = st.number_input(
        "Number of Bathrooms",
        min_value=1,
        max_value=20,
        value=2
    )

    age = st.number_input(
        "Age of House (Years)",
        min_value=0,
        value=5
    )

    location = st.selectbox(
        "Location",
        label_encoders["Location"].classes_
    )

    furnishing = st.selectbox(
        "Furnishing Status",
        label_encoders["Furnishing_Status"].classes_
    )

    property_type = st.selectbox(
        "Property Type",
        label_encoders["Property_Type"].classes_
    )

    parking = st.number_input(
        "Parking Spaces",
        min_value=0,
        value=1
    )

    garden = st.selectbox(
        "Garden Available (0 = No, 1 = Yes)",
        [0, 1]
    )

    distance = st.number_input(
        "Distance to City Center (Km)",
        min_value=0.0,
        value=5.0
    )

    submit = st.form_submit_button("Predict House Price")

# Prediction
if submit:

    # Feature engineering
    total_room = bedrooms + bathrooms

    area_per_bedrooms = area / bedrooms

    bathrooms_per_bedrooms = bathrooms / bedrooms

    # Create input DataFrame
    input_data = pd.DataFrame([{
        "Area_Sqft": area,
        "Bedrooms": bedrooms,
        "Bathrooms": bathrooms,
        "Age_Years": age,
        "Location": location,
        "Furnishing_Status": furnishing,
        "Property_Type": property_type,
        "Parking_Spaces": parking,
        "Garden_Available": garden,
        "Distance_To_City_Center_Km": distance,
        "Area_Per_Bedrooms": area_per_bedrooms,
        "Bathrooms_per_Bedrooms": bathrooms_per_bedrooms,
        "Total Room": total_room
    }])

    # Apply label encoding
    for column, encoder in label_encoders.items():
        input_data[column] = encoder.transform(
            input_data[column]
        )

    # Apply scaling
    input_data[numerical_features] = scaler.transform(
        input_data[numerical_features]
    )

    # Maintain training feature order
    input_data = input_data[feature_columns]

    # Predict
    prediction = model.predict(input_data)[0]

    # Display result
    st.success("Prediction completed successfully!")

    st.subheader("Predicted House Price")

    st.title(f"{prediction:,.2f}")
