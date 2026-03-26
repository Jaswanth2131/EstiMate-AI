import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import joblib
from sklearn.model_selection import train_test_split
import warnings
warnings.filterwarnings('ignore')

# Set aesthetic styling
plt.style.use('dark_background')
sns.set_theme(style="darkgrid", rc={"axes.facecolor": "#0d1117", "figure.facecolor": "#0d1117", "text.color": "#e6edf3", "axes.labelcolor": "#e6edf3", "xtick.color": "#e6edf3", "ytick.color": "#e6edf3"})

def load_data():
    df = pd.read_csv("housing.csv")
    df["rooms_per_household"] = df["total_rooms"] / df["households"]
    df["bedrooms_per_household"] = df["total_bedrooms"] / df["households"]
    features = ["housing_median_age", "median_income", "rooms_per_household", "bedrooms_per_household", "ocean_proximity"]
    target = "median_house_value"
    return train_test_split(df[features], df[target], test_size=0.2, random_state=42)

def main():
    print("Loading model and data...")
    pipeline = joblib.load("model.pkl")
    X_train, X_test, y_train, y_test = load_data()
    
    # 1. ACTUAL VS PREDICTED SCATTER PLOT
    print("Generating Actual vs Predicted graph...")
    y_pred = pipeline.predict(X_test)
    
    plt.figure(figsize=(10, 6))
    
    # Plot a sample of points for clarity
    sample_idx = np.random.choice(len(y_test), 1000, replace=False)
    plt.scatter(y_test.iloc[sample_idx], y_pred[sample_idx], alpha=0.5, color="#58a6ff", edgecolor='none')
    
    # Plot perfect prediction line
    max_val = max(y_test.max(), y_pred.max())
    plt.plot([0, max_val], [0, max_val], 'r--', lw=2, color="#3fb950")
    
    plt.title('Actual vs. Predicted House Prices', fontsize=16, pad=15, fontweight='bold')
    plt.xlabel('Actual Price (USD)', fontsize=12)
    plt.ylabel('Predicted Price (USD)', fontsize=12)
    plt.grid(color='#30363d', linestyle='-', linewidth=0.5, alpha=0.5)
    plt.tight_layout()
    plt.savefig("actual_vs_predicted.png", dpi=300, bbox_inches='tight', transparent=True)
    plt.close()
    
    # 2. FEATURE IMPORTANCE BAR CHART
    print("Generating Feature Importance graph...")
    # The random forest is the second step in the pipeline
    rf_model = pipeline.named_steps['regressor']
    importances = rf_model.feature_importances_
    
    # Get feature names from preprocessor
    preprocessor = pipeline.named_steps['preprocessor']
    # numeric features:
    num_features = ["housing_median_age", "median_income", "rooms_per_household", "bedrooms_per_household"]
    
    # categorical features (OneHotEncoder):
    cat_encoder = preprocessor.transformers_[1][1].named_steps['onehot']
    cat_features = cat_encoder.get_feature_names_out(["ocean_proximity"])
    
    all_features = num_features + list(cat_features)
    
    # Create DataFrame
    feat_df = pd.DataFrame({
        'Feature': all_features,
        'Importance': importances
    }).sort_values(by='Importance', ascending=True)
    
    # Clean names for display
    feat_df['Feature'] = feat_df['Feature'].str.replace('ocean_proximity_', 'Location: ')
    feat_df['Feature'] = feat_df['Feature'].str.replace('_', ' ').str.title()
    
    plt.figure(figsize=(10, 6))
    bars = plt.barh(feat_df['Feature'], feat_df['Importance'], color="#937ab9", edgecolor='none')
    
    # Color the top feature differently
    bars[-1].set_color('#58a6ff')
    
    plt.title('Random Forest Feature Importance', fontsize=16, pad=15, fontweight='bold')
    plt.xlabel('Relative Importance', fontsize=12)
    plt.grid(color='#30363d', linestyle='-', linewidth=0.5, alpha=0.5, axis='x')
    
    plt.tight_layout()
    plt.savefig("feature_importance.png", dpi=300, bbox_inches='tight', transparent=True)
    plt.close()
    print("Graphs generated successfully!")

if __name__ == "__main__":
    main()
