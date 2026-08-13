# 📧 Spam Email Detector

A simple **Machine Learning-based Spam Email Detector** built using Python and Scikit-learn. The project classifies an email message as either **Spam** or **Not Spam** using the **Multinomial Naive Bayes** algorithm.

## 🚀 Features

* Takes an email message as user input
* Converts text into numerical features using `CountVectorizer`
* Uses `Multinomial Naive Bayes` for classification
* Predicts whether the email is **Spam** or **Not Spam**
* Simple and beginner-friendly implementation

## 🛠️ Technologies Used

* **Python**
* **Pandas**
* **Scikit-learn**
* **CountVectorizer**
* **Multinomial Naive Bayes**

## 📂 Project Structure

```text
Spam-Detector/
│
├── emails.csv
├── spam_detector.py
└── README.md
```

## 📊 Dataset

The project uses an `emails.csv` dataset containing two columns:

```text
text
label
```

Example:

```text
text: "Congratulations! You won a free prize!"
label: spam
```

Labels should contain:

* `spam` — Spam email
* `ham` — Not spam email

## ⚙️ How It Works

1. The dataset is loaded using Pandas.
2. Email text is converted into numerical features using `CountVectorizer`.
3. The email labels are used as target values.
4. A `MultinomialNB` model is trained on the dataset.
5. The user enters an email message.
6. The trained model predicts whether the message is spam or not.

## ▶️ How to Run

### 1. Clone the repository

```bash
git clone <your-repository-link>
cd Spam-Detector
```

### 2. Install dependencies

```bash
pip install pandas scikit-learn
```

### 3. Run the program

```bash
python spam_detector.py
```

### 4. Enter an email message

```text
Enter your email message: Congratulations! You won a free prize!
```

Output:

```text
❌ This email is SPAM
```

For a normal email:

```text
Enter your email message: Hi, how are you doing today?
```

Output:

```text
✅ This email is NOT SPAM
```

## 🧠 Machine Learning Algorithm

The project uses **Multinomial Naive Bayes**, a commonly used classification algorithm for text-based problems such as spam detection.

`CountVectorizer` converts the words in the email into numerical feature vectors that can be processed by the machine learning model.

## 🔮 Future Improvements

* Add a train/test split
* Display model accuracy and confusion matrix
* Use TF-IDF instead of only word counts
* Create a web interface using Flask
* Improve preprocessing with stop-word removal and text cleaning
* Support bulk email classification

## 👩‍💻 Author

**Debadrita Das**
