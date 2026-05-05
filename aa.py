import cv2
import numpy as np
from keras.models import load_model

# Load the pre-trained fire detection model
model_path = "path/to/your/trained/model.h5"
model = load_model(model_path)


# Function to preprocess an image
def preprocess_image(image_path):
    image = cv2.imread(image_path)
    image = cv2.resize(image, (224, 224))
    image = image / 255.0  # Normalize pixel values
    return image


# Function to predict fire or non-fire
def predict_fire(image_path):
    image = preprocess_image(image_path)
    image = np.expand_dims(image, axis=0)  # Add batch dimension
    prediction = model.predict(image)
    return prediction[0][0]  # Probability of fire (0 to 1)


# Example usage
if _name_ == "_main_":
    test_image_path = "path/to/your/test/image.jpg"
    fire_probability = predict_fire(test_image_path)

    if fire_probability > 0.5:
        print("Fire detected! Probability:", fire_probability)
    else:
        print("No fire detected. Probability:", fire_probability)
