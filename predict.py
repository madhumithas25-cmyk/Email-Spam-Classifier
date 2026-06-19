import pickle

with open("spam_model.pkl", "rb") as f:
    model = pickle.load(f)

email = input("Enter email message: ")

prediction = model.predict([email])

print("Prediction:", prediction[0])

