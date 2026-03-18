from sklearn.feature_extraction.text import TfidfVectorizer

def vectorize(texts):
    # Create TF-IDF object
    tfidf = TfidfVectorizer()

    # Convert text to vectors (numerical form)
    vectors = tfidf.fit_transform(texts)

    return vectors