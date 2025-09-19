

from App import get_prediction

# path to trained model
model_path = r"C:\Users\91630\Documents\phishing_Detection\random_forest_model.h5"

# input url
url = "www.tesla.com/"

# returns probability of url being malicious
prediction = get_prediction(url,model_path)
print(prediction)

