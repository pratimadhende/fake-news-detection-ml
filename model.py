from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression

def train_model(data):

    X = data["content"]
    y = data["label"]

    vectorizer = TfidfVectorizer(stop_words="english")

    X_vector = vectorizer.fit_transform(X)

    X_train,X_test,y_train,y_test = train_test_split(
        X_vector,y,test_size=0.2,random_state=42
    )

    model = LogisticRegression(max_iter=1000)

    model.fit(X_train,y_train)

    accuracy = model.score(X_test,y_test)

    print("Model Accuracy:",accuracy)

    return model,vectorizer