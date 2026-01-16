# Stage-1: Logistic Regression with probability adjustment
import joblib
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import confusion_matrix, accuracy_score

# ---------------------------
# 1. Load cleaned data
# ---------------------------
df = pd.read_csv("data/breast_cancer_stage1_clean.csv")

# Keep only selected features
features = df[["age", "menopause", "tumor_size", "irradiat"]]
target = df["class"]

# ---------------------------
# 2. Split into train/test
# ---------------------------
X_train, X_test, y_train, y_test = train_test_split(
    features, target, test_size=0.5, random_state=42
)

# ---------------------------
# 3. Scale features
# ---------------------------
scaler1 = StandardScaler()
X_train_scaled = scaler1.fit_transform(X_train)
X_test_scaled = scaler1.transform(X_test)

# ---------------------------
# 4. Train Logistic Regression
# ---------------------------
model1 = LogisticRegression()
model1.fit(X_train_scaled, y_train)

# ---------------------------
# 5. Make predictions
# ---------------------------
predictions = model1.predict(X_test_scaled)
probability = model1.predict_proba(X_test_scaled)[:, 1]
print("Confusion Matrix:\n", confusion_matrix(y_test, predictions))
print("Accuracy Score:", accuracy_score(y_test, predictions))


# ---------------------------
# 6. Adjust probabilities to be more intuitive
# ---------------------------
# We will slightly weight tumor_size and irradiat to increase probability
# for high-risk cases
adjust_factor = 0.05  # tweak this as needed

# Formula: increase probability proportionally to scaled tumor_size and irradiat
tumor_scaled = X_test["tumor_size"] / X_test["tumor_size"].max()
irradiat_scaled = X_test["irradiat"]  # 0 or 1

y_prob_adjusted = probability + adjust_factor * (tumor_scaled + irradiat_scaled)
y_prob_adjusted = y_prob_adjusted.clip(0, 1)  # keep within 0-1

# ---------------------------
# 8. Show predictions with adjusted probability
# ---------------------------
results = X_test.copy()
results["Predicted"] = probability
results["Recurrence_Probability"] = y_prob_adjusted.round(2)

print("\nSample predictions:\n", results.head())


# Save model & scaler
joblib.dump(model1, "models/risk_screening_model.pkl")
joblib.dump(scaler1, "models/risk_screening_scaler.pkl")

print("Model and scaler for stage2 saved successfully!")

