import pandas as pd
import numpy as np
import tensorflow as tf
from tensorflow import keras
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from tensorflow.keras.preprocessing.text import Tokenizer
from tensorflow.keras.preprocessing.sequence import pad_sequences

# 1. Dataset loader
# Replace 'data.csv' with your dataset
# Columns: ['message', 'label']
df = pd.read_csv('data.csv')

# 2. Text cleaning (simple example)
pip install pandas tensorflow scikit-learnpip install pandas tensorflow scikit-learnpip install pandas tensorflow scikit-learnpip install pandas tensorflow scikit-learnpip install pandas tensorflow scikit-learnpip install pandas tensorflow scikit-learnpip install pandas tensorflow scikit-learnpip install pandas tensorflow scikit-learnpip install pandas tensorflow scikit-learnpip install pandas tensorflow scikit-learndef clean_text(text):
    text = text.lower()
    text = ''.join(c for c in text if c.isalnum() or c.isspace())
    return text

df['message'] = df['message'].apply(clean_text)

# 3. Tokenization
max_words = 5000
max_len = 50
tokenizer = Tokenizer(num_words=max_words, oov_token='<OOV>')
tokenizer.fit_on_texts(df['message'])
sequences = tokenizer.texts_to_sequences(df['message'])
padded = pad_sequences(sequences, maxlen=max_len, padding='post')

# 4. Label encoding
le = LabelEncoder()
labels = le.fit_transform(df['label'])

# 5. Model training (LSTM)
X_train, X_test, y_train, y_test = train_test_split(padded, labels, test_size=0.2, random_state=42)
model = keras.Sequential([
    keras.layers.Embedding(max_words, 64, input_length=max_len),
    keras.layers.LSTM(64),
    keras.layers.Dense(32, activation='relu'),
    keras.layers.Dense(len(le.classes_), activation='softmax')
])
model.compile(loss='sparse_categorical_crossentropy', optimizer='adam', metrics=['accuracy'])
history = model.fit(X_train, y_train, epochs=5, validation_data=(X_test, y_test))

# 6. Evaluation metrics
loss, acc = model.evaluate(X_test, y_test)
print(f"Accuracy: {acc}")

# 7. Export to TFLite
model.save('sms_fraud_model.h5')
converter = tf.lite.TFLiteConverter.from_keras_model(model)
tflite_model = converter.convert()
with open('sms_fraud_model.tflite', 'wb') as f:
    f.write(tflite_model)

# Save tokenizer and label encoder
import pickle
with open('tokenizer.pkl', 'wb') as f:
    pickle.dump(tokenizer, f)
with open('label_encoder.pkl', 'wb') as f:
    pickle.dump(le, f)
