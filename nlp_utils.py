import json
import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
from sklearn.feature_extraction.text import TfidfVectorizer
import os

# Download necessary NLTK data - run once
try:
    nltk.find('corpora/stopwords.zip')
except LookupError:
    nltk.download('stopwords')
try:
    nltk.find('tokenizers/punkt.zip')
except LookupError:
    nltk.download('punkt')
try:
    nltk.find('tokenizers/punkt_tab.zip')
except LookupError:
    nltk.download('punkt_tab')

def load_corpus(subject):
    """Loads the corpus text for a given subject."""
    corpus_path = os.path.join(os.path.dirname(__file__), 'data', 'corpus.json')
    try:
        with open(corpus_path, 'r') as f:
            data = json.load(f)
            return data.get(subject, "")
    except Exception as e:
        print(f"Error loading corpus: {e}")
        return ""

def preprocess_text(text):
    """Tokenizes and removes stopwords from text."""
    stop_words = set(stopwords.words('english'))
    word_tokens = word_tokenize(text.lower())
    
    # Filter out stopwords and non-alphabetic tokens
    filtered_text = " ".join([w for w in word_tokens if not w in stop_words and w.isalpha()])
    return filtered_text

def extract_keywords(subject, top_n=10):
    """Extracts top keywords for a subject using TF-IDF."""
    text = load_corpus(subject)
    if not text:
        return []
    
    # Preprocess text
    clean_text = preprocess_text(text)
    
    # We create a dummy corpus to fit the vectorizer by using sentences as documents
    sentences = nltk.sent_tokenize(text)
    clean_sentences = [preprocess_text(s) for s in sentences if s.strip()]
    if not clean_sentences:
        clean_sentences = [clean_text] # fallback
    
    vectorizer = TfidfVectorizer()
    try:
        tfidf_matrix = vectorizer.fit_transform(clean_sentences)
        feature_names = vectorizer.get_feature_names_out()
        
        # Sum tf-idf scores for each word across all sentences
        scores = tfidf_matrix.sum(axis=0).A1
        keyword_scores = dict(zip(feature_names, scores))
        
        # Sort and get top N
        sorted_keywords = sorted(keyword_scores.items(), key=lambda x: x[1], reverse=True)
        top_keywords = [k[0] for k in sorted_keywords[:top_n]]
        return top_keywords
        
    except Exception as e:
        print(f"TF-IDF extraction error: {e}")
        # Fallback to simple unique words if TF-IDF fails (e.g. text too short)
        return list(set(clean_text.split()))[:top_n]
