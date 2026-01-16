import joblib
import numpy as np
import pandas as pd
import seaborn as sns
from matplotlib import pyplot as plt
from sklearn.calibration import CalibratedClassifierCV
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import confusion_matrix, accuracy_score
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler


columns = ["id", "diagnosis",
           "radius_mean", "texture_mean", "perimeter_mean", "area_mean", "smoothness_mean",
           "compactness_mean", "concavity_mean", "concave_points_mean", "symmetry_mean", "fractal_dimension_mean",
           "radius_se", "texture_se", "perimeter_se", "area_se", "smoothness_se",
           "compactness_se", "concavity_se", "concave_points_se", "symmetry_se", "fractal_dimension_se",
           "radius_worst", "texture_worst", "perimeter_worst", "area_worst", "smoothness_worst",
           "compactness_worst", "concavity_worst", "concave_points_worst", "symmetry_worst", "fractal_dimension_worst"]

df = pd.read_csv("data/breast_cancer_stage2_clean_wdbc.data", header=None, names=columns)


# Map target
df["diagnosis"] = df["diagnosis"].map({"M":1, "B":0})


# Drop ID column
df = df.drop("id", axis=1)


# Features and target
target = df["diagnosis"]
features = df.drop("diagnosis", axis =1)

# Save feature order 🔥
FEATURE_ORDER = features.columns.tolist()
joblib.dump(FEATURE_ORDER, "models/clinical_diagnosis_feature_order.pkl")

X_train, X_test, y_train, y_test = train_test_split(features, target, test_size=0.2, random_state=42,  stratify=target)

# Scale features
scaler2 = StandardScaler()
X_train_scaled = scaler2.fit_transform(X_train)
X_test_scaled = scaler2.transform(X_test)


base_model  = LogisticRegression(max_iter=1000)
model2 = CalibratedClassifierCV(
    base_model,
    method="sigmoid",
    cv=5
)
model2.fit(X_train_scaled, y_train)


predictions = model2.predict(X_test_scaled)
print(f"Confusion matrix: ", confusion_matrix(y_test, predictions))
print(f"Accuracy score : ", accuracy_score(y_test,predictions))



cm = confusion_matrix(y_test, predictions)
sns.heatmap(cm, annot=True, fmt='d', cmap='Blues')
plt.xlabel("Predicted")
plt.ylabel("Actual")
plt.show()

# Save model and scaler
joblib.dump(model2, "models/clinical_diagnosis_model.pkl")
joblib.dump(scaler2, "models/clinical_diagnosis_scaler.pkl")

print("Model and scaler for stage2 saved successfully!")


