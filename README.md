# HCL ML Metaflow Project

This project demonstrates a machine learning workflow using Metaflow for pipeline orchestration and MLflow for model tracking, registry, and serving.

## `ml_metaflow` Directory

The `ml_metaflow` directory contains the core scripts for the machine learning pipeline:

- **`mlflow_models.py`**: This script defines a `metaflow` pipeline (`Mlmetaflow`) that trains a Random Forest Classifier on the breast cancer dataset. It leverages `mlflow` to log the trained model, performance metrics (accuracy, recall, precision, F1-score), and registers the final model in the MLflow Model Registry with the name "BreastCancerClassifier".

- **`titanic.py`**: This script contains a separate `metaflow` pipeline (`MlFlow`) for training a Random Forest Classifier on the wine dataset. It serves as an additional example of a Metaflow pipeline but does not integrate with MLflow for tracking.

- **`serve.py`**: This is a Flask application that loads the latest version of the "BreastCancerClassifier" from the MLflow Model Registry. It exposes a `/predict` endpoint, allowing you to get predictions from the trained model via API requests.

- **`inference.py`**: This is a client script that demonstrates how to send a prediction request to the Flask server (`serve.py`). It sends sample data to the `/predict` endpoint and prints the model's prediction.

## How to Run

Follow these steps to train the model, run the prediction server, and see the output.

### 1. Install Dependencies

This project uses `uv` for package management. Install the required dependencies from `pyproject.toml`:

```bash
uv pip install -e .
uv pip install 'metaflow>=2.19.13' 'mlflow>=3.7.0' 'scikit-learn>=1.7.2' 'seaborn>=0.13.2' 'numpy>=1.26.4' 'requests>=2.31.0' 'flask>=3.0.3' 'gunicorn>=22.0.0'
```

### 2. Train and Register the Model

Run the Metaflow pipeline to train the classifier and register it in the MLflow Model Registry.

```bash
python3 ml_metaflow/mlflow_models.py run
```

### 3. Start the Prediction Server

Start the Flask server to serve the trained model. It will listen on port `5001`.

```bash
python3 ml_metaflow/serve.py
```

### 4. Get a Prediction

In a **new terminal window** (while the server is running), execute the inference script to send a sample request and receive a prediction.

```bash
python3 ml_metaflow/inference.py
```

You will see the prediction output in the inference terminal, and the server terminal will log the data it received.