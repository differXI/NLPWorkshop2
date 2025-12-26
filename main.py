import pandas as pd
import re
import kagglehub
import nltk
import emoji
import textstat
import time

from nltk.corpus import stopwords
from nltk.tokenize import sent_tokenize, word_tokenize
from nltk.stem import PorterStemmer, WordNetLemmatizer

# -----------------------------------------
# NLTK setup
# -----------------------------------------
nltk.download('punkt')
nltk.download('stopwords')
nltk.download('wordnet')

# -----------------------------------------
# Start total timer
# -----------------------------------------
total_start = time.time()

# -----------------------------------------
# Load IMDB Dataset (50K)
# -----------------------------------------
path = kagglehub.dataset_download(
    "lakshmi25npathi/imdb-dataset-of-50k-movie-reviews"
)
df = pd.read_csv(path + "/IMDB Dataset.csv")

# -----------------------------------------
# STEP 1: Text Cleaning (Regex)
# -----------------------------------------
def clean_text(text):
    text = emoji.replace_emoji(text, replace='')
    text = re.sub(r'[^a-zA-Z\s]', '', text)
    text = re.sub(r'\s+', ' ', text)
    return text.strip()

df['clean_review'] = df['review'].apply(clean_text)

# -----------------------------------------
# STEP 2: Tokenization
# -----------------------------------------
df['sentences'] = df['clean_review'].apply(sent_tokenize)
df['words'] = df['clean_review'].apply(word_tokenize)

# -----------------------------------------
# STEP 3: Lowercasing & Stopword Removal
# -----------------------------------------
stop_words = set(stopwords.words('english'))

df['filtered_words'] = df['words'].apply(
    lambda words: [w.lower() for w in words if w.lower() not in stop_words]
)

# -----------------------------------------
# STEP 4: Stemming & Lemmatization
# -----------------------------------------
stemmer = PorterStemmer()
lemmatizer = WordNetLemmatizer()

df['stemmed_words'] = df['filtered_words'].apply(
    lambda words: [stemmer.stem(w) for w in words]
)

df['lemmatized_words'] = df['filtered_words'].apply(
    lambda words: [lemmatizer.lemmatize(w) for w in words]
)

# -----------------------------------------
# FINAL: ONE OVERALL FLESCH SCORE FUNCTION
# -----------------------------------------
def overall_flesch_score(texts):
    grade_sum = 0.0
    ease_sum = 0.0
    count = 0

    for text in texts:
        sentences = sent_tokenize(text)

        for s in sentences:
            words = s.split()

            if len(words) < 5 or len(words) > 40:
                continue

            g = textstat.flesch_kincaid_grade(s)
            e = textstat.flesch_reading_ease(s)

            if 0 <= g <= 20 and -100 <= e <= 120:
                grade_sum += g
                ease_sum += e
                count += 1

    return grade_sum / count, ease_sum / count

# -----------------------------------------
# Readability BEFORE cleaning (time)
# -----------------------------------------
start_before = time.time()
fk_grade_before, fk_ease_before = overall_flesch_score(df['review'])
time_before = time.time() - start_before

# -----------------------------------------
# Readability AFTER cleaning (time)
# -----------------------------------------
start_after = time.time()
fk_grade_after, fk_ease_after = overall_flesch_score(df['clean_review'])
time_after = time.time() - start_after

# -----------------------------------------
# End total timer
# -----------------------------------------
total_time = time.time() - total_start

# -----------------------------------------
# OUTPUT (Workshop style)
# -----------------------------------------
print("Before Cleaning")
print(f"Flesch-Kincaid Grade Level: {fk_grade_before}")
print(f"Flesch Reading Ease: {fk_ease_before}")
print(f"Processing Time: {time_before:.2f} seconds\n")

print("After Cleaning")
print(f"Flesch-Kincaid Grade Level: {fk_grade_after}")
print(f"Flesch Reading Ease: {fk_ease_after}")
print(f"Processing Time: {time_after:.2f} seconds\n")

print(f"Total Processing Time: {total_time:.2f} seconds")
