# Fake News Detection Using Machine Learning

This project builds a Fake News Detection system using Natural Language Processing (NLP) and Machine Learning techniques. The model analyzes news articles and predicts whether the news is **Real** or **Fake**.

---

## Project Overview

Fake news spreads quickly through social media and online platforms. Detecting fake news automatically is an important task in data science and artificial intelligence.

This project uses **TF-IDF vectorization** to convert text data into numerical features and a **Logistic Regression classifier** to classify news articles.

---

## Features

- Data preprocessing and cleaning
- Text feature extraction using TF-IDF
- Machine learning classification model
- Fake vs Real news prediction
- Command-line interface for testing predictions

---

## Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- Natural Language Processing (NLP)

---

## Dataset

This project uses the **Fake or Real News Dataset**.

Dataset file:
fake_or_real_news.csv

The dataset contains news articles labeled as **FAKE** or **REAL**.

---

## Project Structure

fake-news-detection

│

├── data

│   └── fake_or_real_news.csv

│

├── src

│   ├── preprocess.py

│   ├── model.py

│   └── predict.py

│

├── app.py

├── requirements.txt

└── README.md

---

## How to Run the Project

### 1 Install required libraries

pip install -r requirements.txt

### 2 Run the program

python app.py

### 3 Enter news text

Example:

Government announces new economic policy to support farmers.

### 4 Output

Prediction: Real News

---

## Machine Learning Workflow

1. Load dataset
2. Preprocess text data
3. Convert text into numerical features using TF-IDF
4. Train machine learning model
5. Predict whether news is fake or real

---

## Future Improvements

- Add deep learning models such as LSTM or BERT
- Build a web interface using Streamlit
- Improve text preprocessing
- Deploy the model as a web application

---

## Author

Pratima Dhende  
BSc Computer Science Student  
Interested in Data Science