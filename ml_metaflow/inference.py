import requests
import json

def make_prediction(url: str, data: list):
    """
    Sends a prediction request to the model serving endpoint.

    Args:
        url (str): The URL of the prediction endpoint.
        data (list): A list of lists containing the feature data for prediction.
    """
    payload = {"instances": data}
    headers = {"Content-Type": "application/json"}

    try:
        response = requests.post(url, data=json.dumps(payload), headers=headers)
        response.raise_for_status()  # Raise an exception for bad status codes (4xx or 5xx)
        
        print("Successfully received a response.")
        print("Status Code:", response.status_code)
        print("Prediction:", json.dumps(response.json(), indent=2))

    except requests.exceptions.RequestException as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    PREDICTION_URL = "http://127.0.0.1:5001/predict"
    
    # Sample data with 30 features, as expected by the breast cancer model.
    # In a real scenario, this would be actual data.
    sample_instance = [[0] * 30]
    
    print(f"Sending a prediction request to {PREDICTION_URL}...")
    make_prediction(PREDICTION_URL, sample_instance)
