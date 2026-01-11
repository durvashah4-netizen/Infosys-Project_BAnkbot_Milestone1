# nlu_engine/infer_intent.py
import json
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.svm import LinearSVC
import numpy as np


class IntentClassifier:
    def __init__(self, intents_path):
        self.intents_path = intents_path
        self.vectorizer = TfidfVectorizer()
        self.model = LinearSVC()
        self.intents = {}

    def load_training_data(self):
        with open(self.intents_path, "r") as f:
            self.intents = json.load(f)

        X, y = [], []
        for intent, examples in self.intents.items():
            for ex in examples:
                X.append(str(ex))
                y.append(intent)

        vectors = self.vectorizer.fit_transform(X)
        self.model.fit(vectors, y)

    def predict(self, text):
        vector = self.vectorizer.transform([text])
        return self.model.predict(vector)[0]

    def add_intent(self, name, examples):
        self.intents[name] = examples
        with open(self.intents_path, "w") as f:
            json.dump(self.intents, f, indent=2)
        self.load_training_data()
    
    def train(self, train_config=None):
    # future ready (for transformer)
        print("Training started with:")
        if train_config:
           print("Epochs:", train_config.epochs)
           print("Batch size:", train_config.batch_size)
           print("Learning rate:", train_config.learning_rate)

        self.load_training_data()
    
    def predict_with_scores(self, text):
        vector = self.vectorizer.transform([text])
        scores = self.model.decision_function(vector)[0]

        intents = self.model.classes_
        scores = np.exp(scores) / np.exp(scores).sum()  # normalize

        result = dict(zip(intents, scores))
        return dict(sorted(result.items(), key=lambda x: x[1], reverse=True))
    

