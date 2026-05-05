# 📩 SMS Spam Detection using Machine Learning

## 🔍 Project Overview

This project builds an SMS Spam Detection system using Natural Language Processing (NLP) and Machine Learning. The goal is to classify messages as **Spam** or **Ham (Not Spam)**.

## ⚙️ Features

* Data Cleaning & Preprocessing
* Text Transformation (Tokenization, Stopword Removal, Stemming)
* Feature Engineering (Characters, Words, Sentences)
* Text Vectorization (TF-IDF / Bag of Words)
* Model Training & Prediction
* Data Visualization (EDA)

## 🧠 Technologies Used

* Python
* Pandas, NumPy
* Scikit-learn
* NLTK
* Matplotlib, Seaborn
* WordCloud

## 📊 Workflow

1. Data Cleaning
2. Exploratory Data Analysis (EDA)
3. Text Preprocessing
4. Feature Engineering
5. Vectorization
6. Model Building
7. Evaluation

## 📁 Project Structure

```
sms-spam-classifier/
│── sms-spam-detection.ipynb
│── spam.csv
│── model.pkl
│── vectorizer.pkl
│── requirements.txt
│── README.md
│── screenshots/
```

## 🚀 How to Run

1. Clone the repository
2. Install dependencies:

```
pip install -r requirements.txt
```

3. Run the notebook or app:

```
python app.py
```

or (for UI):

```
python -m streamlit run app.py
```

## 📈 Result

The model can successfully classify SMS messages into **Spam** or **Ham** using trained machine learning techniques.

## 📌 Future Improvements

* Build a web app (Streamlit/Flask)
* Improve model accuracy
* Deploy the system online

---

## 📸 Screenshots

### 🖥️ 1. Home Interface

![Home](home.png)

---

### 🧪 2. Spam Detection Example

![Spam](spam.png)

---

### ✅ 3. Safe Message Detection

![Ham](ham.png)

---

⭐ If you like this project, consider giving it a star!
