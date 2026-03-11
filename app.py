from src.preprocess import load_data
from src.model import train_model
from src.predict import predict_news

data = load_data()

model,vectorizer = train_model(data)

news = input("Enter news text: ")

result = predict_news(news,model,vectorizer)

print("Prediction:",result)