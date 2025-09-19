from tensorflow import keras
from Feature_Extractor import extract_features


# ------------------------------------------------------------------------

# This function takes the url and returns probability value

import numpy as np

def get_prediction(url, model_path):
    print("Loading the model...")
    model = keras.models.load_model(model_path)

    print("Extracting features from url...")
    url_features = extract_features(url)  # Assuming this function extracts the features
    
    # Convert the list to a NumPy array
    url_features = np.array(url_features)

    # Ensure the features are in the correct shape for prediction (e.g., [1, num_features])
    url_features = url_features.reshape(1, -1)  # Reshape to 2D array (1, num_features)
    
    print("Making prediction...")
    prediction = model.predict(url_features)
    return prediction

