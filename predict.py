def predict_news(text,model,vectorizer):

    text_vector = vectorizer.transform([text])

    prediction = model.predict(text_vector)

    if prediction[0] == 1:
        return "Real News"
    else:
        return "Fake News"