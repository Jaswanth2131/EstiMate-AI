from flask import Flask, request, jsonify, render_template
import joblib
import pandas as pd
import os

app = Flask(__name__)

# Load the trained model pipeline
MODEL_PATH = "model.pkl"
if os.path.exists(MODEL_PATH):
    model_pipeline = joblib.load(MODEL_PATH)
else:
    model_pipeline = None
    print("Warning: model.pkl not found. Please train the model first.")

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():
    if not model_pipeline:
        return jsonify({"error": "Model not loaded"}), 500
        
    try:
        data = request.json
        print("Received data:", data)
        
        # Extract and transform inputs from UI
        # 1. Location -> ocean_proximity
        ocean_proximity = data.get("location", "NEAR BAY")
        
        # 2. Area -> Approx rooms (assuming 1 room = ~200 sq.ft)
        area = float(data.get("area", 1500))
        rooms_per_household = max(1.0, area / 200.0)
        
        # 3. Bedrooms -> bedrooms_per_household
        bedrooms_per_household = float(data.get("bedrooms", 3))
        
        # 4. Property Age -> housing_median_age
        housing_median_age = float(data.get("age", 20))
        
        # 5. Income -> scale from reasonable default or user input
        # California dataset income is capped at ~15 ($150k)
        # We will assume a default of 5 ($50k) if not provided
        median_income = float(data.get("income", 5.0))
        
        # Construct DataFrame for the pipeline
        input_data = pd.DataFrame([{
            "housing_median_age": housing_median_age,
            "median_income": median_income,
            "rooms_per_household": rooms_per_household,
            "bedrooms_per_household": bedrooms_per_household,
            "ocean_proximity": ocean_proximity
        }])
        
        # Predict
        prediction = model_pipeline.predict(input_data)[0]
        
        # Display the predicted price safely
        # Note: dataset prices are capped at 500000 generally
        predicted_price = max(0, round(prediction, 2))
        
        return jsonify({
            "success": True, 
            "price": predicted_price,
            "formatted_price": f"${predicted_price:,.2f}"
        })
        
    except Exception as e:
        print("Error during prediction:", e)
        return jsonify({"success": False, "error": str(e)}), 400

if __name__ == "__main__":
    app.run(debug=True, port=5000)
