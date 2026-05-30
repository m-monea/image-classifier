import tensorflow as tf
import numpy as np

nome_file = input("Inserisci il nome della foto: ")

img = tf.keras.utils.load_img(
    nome_file,
    target_size=(128, 128)
)
img_array = tf.keras.utils.img_to_array(img)
img_array = np.expand_dims(img_array, 0)

model = tf.keras.models.load_model("model/animal_classifier.h5")
prediction = model.predict(img_array)

classes = ["cat", "dog"]

index = np.argmax(prediction)
confidence = prediction[0][index] * 100

print(f"Predizione: {classes[index]}")
print(f"Confidenza: {confidence:.2f}%")