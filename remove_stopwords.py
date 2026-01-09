import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize

text = "This is a very simple example for understanding stopwords "

words=word_tokenize(text)
print(words)
stop_words = stopwords.words()
print(stop_words)

filtered_words = []

for word in words:
    if word.lower() in stop_words:
        filtered_words.append(word)

print("this is my stop word list ",filtered_words)
