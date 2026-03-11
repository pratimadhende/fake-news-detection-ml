import pandas as pd

def load_data():

    data = pd.read_csv("data/fake_or_real_news.csv",encoding="latin1")

    #remove missing rows
    data=data.dropna()
    
    #combine title and text
    data["content"]=data["title"] + " " + data["text"]

    data = data[["content","label"]]

    data["label"] = data["label"].apply(lambda x: 1 if x == "REAL" else 0)

    return data