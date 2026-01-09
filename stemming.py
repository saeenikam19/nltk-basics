from nltk.tokenize import word_tokenize
from nltk.stem import PorterStemmer, WordNetLemmatizer

text = "cats running studies"

words = word_tokenize(text)

ps = PorterStemmer()
lemmatizer = WordNetLemmatizer()

print("Stemming:")
for i in words:
    print(i, "->", ps.stem(i))

print("\nLemmatization:")
for w in words:
    print(w, "->", lemmatizer.lemmatize(w, pos='v'))
