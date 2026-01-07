import mlflow
from flask import Flask, request, jsonify
import numpy as np
from mlflow.tracking import MlflowClient

# Load the registered model from MLflow
model_name = "BreastCancerClassifier"
model_uri = f"models:/{model_name}/latest"

# --- Get and print model details ---
print("="*80)
print(f"Loading model: {model_name}")
try:
    client = MlflowClient()
    latest_version_info = client.get_model_version_by_alias(model_name, "latest")
    print(f"Version: {latest_version_info.version}")
    print(f"Stage: {latest_version_info.current_stage}")
    print(f"Run ID: {latest_version_info.run_id}")
    print(f"Source: {latest_version_info.source}")
except Exception as e:
    print(f"Could not retrieve model details from MLflow. Error: {e}")
print("="*80)
# ------------------------------------

model = mlflow.pyfunc.load_model(model_uri)

app = Flask(__name__)

@app.route("/predict", methods=["POST"])
def predict():
    """
    Endpoint to receive data and return model predictions.
    """
    try:
        # Get data from the POST request
        data = request.get_json(force=True)
        print(f"Received data for prediction: {data}")

        # The input data is expected to be a list of lists, where each inner list
        # contains the features for a single prediction.
        features = np.array(data['instances'])
        
        # Make predictions
        predictions = model.predict(features)
        
        # Return the predictions as JSON
        return jsonify({"predictions": predictions.tolist()})

    except Exception as e:
        return jsonify({"error": str(e)}), 400

if __name__ == "__main__":
    # You can run this app with a WSGI server like Gunicorn in production
    app.run(host="0.0.0.0", port=5001, debug=True)
