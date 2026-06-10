import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB

# Load dataset
data = pd.read_csv("emails.csv")

# Convert text to numbers
vectorizer = CountVectorizer()
X = vectorizer.fit_transform(data["text"])

# Convert labels to numbers
y = data["label"]

# Train model
model = MultinomialNB()
model.fit(X, y)

# Take user input
email = input("Enter your email message: ")

# Convert input to number format
email_vector = vectorizer.transform([email])

# Predict
result = model.predict(email_vector)

# Display result
if result[0] == "spam":
    print("❌ This email is SPAM")
else:
    print("✅ This email is NOT SPAM")
