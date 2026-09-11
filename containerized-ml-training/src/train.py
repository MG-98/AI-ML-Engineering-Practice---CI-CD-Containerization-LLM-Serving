# src/train.py
import argparse
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
import joblib
import os

def train_model(input_dir, output_dir, C):
    """Loads data, trains a model, and saves it."""
    print(f"Loading data from: {input_dir}")
    # Assuming iris.csv is in the input directory
    data_path = os.path.join(input_dir, 'iris.csv')
    try:
        iris_df = pd.read_csv(data_path)
    except FileNotFoundError:
        print(f"Error: Could not find {data_path}. Make sure iris.csv is mounted correctly.")
        return

    print("Data loaded successfully.")
    X = iris_df[['sepal.length', 'sepal.width', 'petal.length', 'petal.width']]
    y = iris_df['variety']

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    print(f"Training Logistic Regression model with C={C}...")
    model = LogisticRegression(C=C, max_iter=200, random_state=42)
    model.fit(X_train, y_train)

    # Evaluate
    y_pred = model.predict(X_test)
    acc = accuracy_score(y_test, y_pred)
    print(f"Model accuracy on test set: {acc:.4f}")

    # Save the model
    os.makedirs(output_dir, exist_ok=True) # Ensure output directory exists
    model_path = os.path.join(output_dir, 'iris_model.joblib')
    joblib.dump(model, model_path)
    print(f"Model saved to: {model_path}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Train a Logistic Regression model on Iris data.")
    parser.add_argument('--input-dir', type=str, required=True, help='Directory containing iris.csv')
    parser.add_argument('--output-dir', type=str, required=True, help='Directory to save the trained model')
    parser.add_argument('--C', type=float, default=1.0, help='Inverse of regularization strength')

    args = parser.parse_args()

    train_model(args.input_dir, args.output_dir, args.C)
