<h1 align="center">EstiMate AI - House Price Prediction System 🏡✨</h1>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.x-blue.svg?logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/Flask-Backend-black.svg?logo=flask&logoColor=white" alt="Flask">
  <img src="https://img.shields.io/badge/Scikit--Learn-Machine%20Learning-orange.svg?logo=scikit-learn&logoColor=white" alt="Scikit-Learn">
  <img src="https://img.shields.io/badge/UI-Glassmorphism-magenta.svg?logo=css3&logoColor=white" alt="Glassmorphism">
</p>

<p align="center">
  <b>A powerful, end-to-end Machine Learning web application predicting real estate prices dynamically using California housing metrics.</b>
</p>

<hr>

## 🚀 Live Demonstration

*Showcasing the seamless Glassmorphism UI, interactive Leaflet Map routing, dynamic Chart.js data visualization, and real-time backend ML inference.*

<p align="center">
  <img src="screenshot.png" alt="EstiMate AI Web Interface" width="800">
</p>

---

## 🌟 Features

- **Advanced Machine Learning Pipeline**: Utilizes a robust `RandomForestRegressor` trained on block-group real estate data, synthetically mapped for accurate single-household metrics ($R^2 > 0.81$).
- **Premium Glassmorphism Aesthetic**: The interface was designed from the ground up prioritizing modern CSS3 standards, deep gradients, hover/focus animations, and custom typography (Inter font).
- **Interactive Mapping (Leaflet.js)**: Automatically pans to the property's region context on an interactive geographic map upon selecting a location.
- **Data Visualization (Chart.js)**: Contextualizes the generated prediction by parsing the estimated cost out into predicted Structure, Land, and Location premiums via a responsive doughnut chart.
- **RESTful API Architecture**: The Flask backend seamlessly and asynchronously transmits data, providing prediction updates in `<0.5 seconds` with zero page reloads.

---

## 🏗️ Architecture

```text
User Input (UI Interface)
      ↓ (Asynchronous Fetch Payload)
Flask Backend API (`/predict`)
      ↓ (Data Imputation & Scaling)
ML Pipeline (`model.pkl` Random Forest)
      ↓ (Estimated Value USD → INR transform)
Frontend (Chart.js Update, Map routing, Price Reveal)
```

---

## 📈 Model Insights

### Feature Importance (Random Forest)
*The machine learning model prioritizes Location and Median Income as the strongest predictors for real estate pricing in this region.*
<p align="center">
  <img src="feature_importance.png" alt="Feature Importance Graph" width="800">
</p>

### Prediction Performance (Actual vs. Expected)
*Our regressor achieves a solid correlation between actual evaluation data and the AI predictions across various pricing tiers.*
<p align="center">
  <img src="actual_vs_predicted.png" alt="Actual vs Predicted Graph" width="800">
</p>

---

## 🛠️ Technology Stack

| Category         | Technologies Used |
|------------------|-------------------|
| **Frontend**     | HTML5, Vanilla CSS3 (Glassmorphism), Vanilla JavaScript |
| **Integrations** | Leaflet.js (Maps), Chart.js (Data Vis), FontAwesome |
| **Backend API**  | Python 3, Flask |
| **Machine Learning** | Scikit-learn, Pandas, NumPy, Joblib |

---

## ⚙️ Local Installation & Usage

### 1. Install Dependencies
Ensure you have Python installed.
```bash
pip install -r requirements.txt
```

### 2. Train the Model
The serialized `model.pkl` must be created. Run the training script:
```bash
python train_model.py
```

### 3. Start the Application
Boot up the Flask application web server:
```bash
python app.py
```

### 4. Access the Web App
Open your local browser and navigate to port `5000` to interact with the application.

---

## 🔮 Future Enhancements
- Connect to live real estate APIs for real-time market drift compensation.
- Deep Learning implementation utilizing PyTorch for nonlinear temporal mapping.
- Incorporate comprehensive Street View logic.


## Author 
- Jaswanth Reddy
