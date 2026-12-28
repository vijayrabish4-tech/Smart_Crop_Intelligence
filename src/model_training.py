
import pandas as pd
import pickle
import os
import matplotlib.pyplot as plt

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    classification_report,
    confusion_matrix,
    ConfusionMatrixDisplay
)

# Load Dataset
df = pd.read_csv("dataset/cleaned_crop_data.csv")

# Separate Input and Output
X = df.drop("Crop", axis=1)
y = df["Crop"]

# Split Dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# Create Random Forest Model
model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

# Train Model
model.fit(X_train, y_train)

# Predict Test Data
y_pred = model.predict(X_test)

# Calculate Performance Metrics
accuracy = accuracy_score(y_test, y_pred)

precision = precision_score(
    y_test, y_pred,
    average="weighted",
    zero_division=0
)

recall = recall_score(
    y_test, y_pred,
    average="weighted",
    zero_division=0
)

f1 = f1_score(
    y_test, y_pred,
    average="weighted",
    zero_division=0
)

# Display Results
print("\nSMART CROP INTELLIGENCE")
print("-------------------------------")

print("Model Training Completed!")

print(f"Accuracy  : {accuracy * 100:.2f}%")
print(f"Precision : {precision * 100:.2f}%")
print(f"Recall    : {recall * 100:.2f}%")
print(f"F1 Score  : {f1 * 100:.2f}%")

print("\nClassification Report:")
print(
    classification_report(
        y_test,
        y_pred,
        labels=model.classes_,
        zero_division=0
    )
)

# Create Images Folder
os.makedirs("images", exist_ok=True)

# Confusion Matrix
cm = confusion_matrix(
    y_test,
    y_pred,
    labels=model.classes_
)

display = ConfusionMatrixDisplay(
    confusion_matrix=cm,
    display_labels=model.classes_
)

display.plot(cmap="Greens", xticks_rotation=45)
plt.title("Crop Prediction - Confusion Matrix")
plt.tight_layout()
plt.savefig("images/confusion_matrix.png")
plt.close()

# Feature Importance Graph
importance = pd.Series(
    model.feature_importances_,
    index=X.columns
).sort_values(ascending=False)

importance.plot(
    kind="bar",
    figsize=(9, 5),
    title="Crop Prediction - Feature Importance"
)

plt.ylabel("Importance")
plt.tight_layout()
plt.savefig("images/feature_importance.png")
plt.close()

# Save Trained Model
os.makedirs("models", exist_ok=True)

with open("models/crop_model.pkl", "wb") as file:
    pickle.dump(model, file)

print("\nConfusion Matrix Saved!")
print("Feature Importance Graph Saved!")
print("Model Saved Successfully!")
