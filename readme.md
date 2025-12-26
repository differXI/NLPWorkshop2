Workshop – Data Preparation

Course: NLP Workshop
Dataset: IMDB Dataset of 50K Movie Reviews
Student ID: 662115020

1. Dataset Description

This workshop uses the IMDB Dataset of 50,000 Movie Reviews, which consists of text reviews labeled with sentiment. The dataset includes both training and testing data and is commonly used for Natural Language Processing (NLP) tasks such as text preprocessing, sentiment analysis, and readability analysis.

2. Data Preparation Steps

The preprocessing pipeline follows the workshop requirements exactly and is divided into the following steps.

Step 1: Text Cleaning

The text cleaning process removes unnecessary characters to prepare the data for further analysis.

Actions performed:

Removed special characters (e.g. punctuation, symbols)

Removed numbers

Removed extra whitespace

Removed emoticons / emojis

This step ensures that the text contains only alphabetic characters and spaces.

Step 2: Tokenization

Tokenization was performed at two levels:

Sentence tokenization: Splitting reviews into individual sentences

Word tokenization: Splitting sentences into individual words

This step is required to support later NLP operations such as stopword removal, stemming, and readability calculation.

Step 3: Lowercasing and Stopword Removal

In this step:

All words were converted to lowercase

Common English stopwords (e.g. the, is, and, of) were removed

This helps reduce noise and focuses the analysis on more meaningful content words.

Step 4: Emoticons, Stemming, and Lemmatization

After stopword removal:

Emoticons were already removed during cleaning

Stemming was applied using Porter Stemmer to reduce words to their root form

Lemmatization was applied to convert words into their base dictionary form

These techniques normalize the text and reduce vocabulary size.

3. Readability Analysis (Flesch-Kincaid)

The Flesch-Kincaid Readability Score was calculated twice:

Before cleaning (raw text)

After cleaning (processed text)

Observed Results

The Flesch-Kincaid Grade Level increased after cleaning

The Flesch Reading Ease decreased after cleaning
(lower score = harder to read)

4. Why the Text Became Harder After Cleaning

Although cleaning is useful for NLP tasks, it can negatively affect readability scores. This behavior is expected and can be explained as follows:

Removal of punctuation

Punctuation marks such as periods and commas help define sentence boundaries.

After cleaning, multiple short sentences may be merged into one long sentence.

This increases the average number of words per sentence, which raises the Flesch-Kincaid grade level.

Stopword removal

Stopwords are usually short and simple words.

Removing them increases the average word length and syllable count.

Higher syllable density makes the text appear more complex to the readability formula.

Readability formulas assume grammatically complete text

Flesch-Kincaid was designed for well-formed, punctuated English.

Aggressive text preprocessing violates these assumptions, leading to higher difficulty scores.

Therefore, the increase in difficulty after cleaning does not indicate worse text quality, but rather a limitation of applying readability formulas to heavily preprocessed text.

5. Regular Expression Explanation (Step 1)
Regular Expression Used
[^a-zA-Z\s]

Manual Translation

This regular expression matches any character that is NOT:

A lowercase English letter (a–z)

An uppercase English letter (A–Z)

A whitespace character (\s)

Purpose

It is used to remove:

Numbers (0–9)

Punctuation marks

Special symbols

Only alphabetic characters and spaces are retained for text processing.