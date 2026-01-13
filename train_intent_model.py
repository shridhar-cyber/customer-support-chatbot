import json
import nltk
from nltk.stem import WordNetLemmatizer
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.preprocessing import LabelEncoder
from sklearn.naive_bayes import MultinomialNB
import pickle

nltk.download('punkt')
nltk.download('wordnet')

lemmatizer = WordNetLemmatizer()

# Load intents
with open('data/intents.json') as f:
    data = json.load(f)

# Prepare training data
texts = []
labels = []

for intent in data['intents']:
    for pattern in intent['patterns']:
        texts.append(pattern)
        labels.append(intent['tag'])

# Encode labels
le = LabelEncoder()
y = le.fit_transform(labels)

# Feature extraction
vectorizer = TfidfVectorizer(tokenizer=nltk.word_tokenize)
X = vectorizer.fit_transform(texts)

# Train model
model = MultinomialNB()
model.fit(X, y)

# Save model, vectorizer, label encoder
pickle.dump(model, open('model/intent_model.pkl', 'wb'))
pickle.dump(vectorizer, open('model/vectorizer.pkl', 'wb'))
pickle.dump(le, open('model/label_encoder.pkl', 'wb'))

print("Model training complete!")
