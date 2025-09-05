# -*- coding: utf-8 -*-
"""
Topic clustering + keyword extraction for Spanish transcripts (teaching-friendly).

1) Read all .txt files from a folder.
2) Build sentence embeddings with a multilingual Sentence-Transformer.
3) Cluster transcripts with KMeans to discover topics.
4) Lemmatize text with spaCy (Spanish) for cleaner keywords.
5) Extract top TF-IDF keywords per topic.
6) Show a simple bar chart for each topic's keywords.

Dependencies (install first, from a terminal):
  pip install sentence-transformers scikit-learn nltk spacy matplotlib
  python -m spacy download es_core_news_sm
"""

import os
import sys
from collections import defaultdict

import numpy as np
import matplotlib.pyplot as plt

from sentence_transformers import SentenceTransformer
from sklearn.cluster import KMeans
from sklearn.feature_extraction.text import TfidfVectorizer

import nltk
from nltk.corpus import stopwords
import spacy

# --------------------------- simple settings ---------------------------

# folder where transcripts live (each file = one transcript)
transcripts_folder = "transcriptions"

# multilingual sentence embedding model (works well for Spanish)
embedding_model = "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"

# how many topic clusters to find
num_topics = 5

# how many keywords to show per topic
top_k_keywords = 10

# vocabulary cap for TF-IDF (keeps things lightweight)
max_tfidf_features = 10000

# random seed for reproducibility
seed = 42

# whether to save charts to disk instead of only showing them
save_figs = False
fig_dir = "figs"

# --------------------------- small helpers ----------------------------

def ensure_nltk_stopwords():
    """Ensures Spanish stopwords are available; downloads them if missing."""
    try:
        _ = stopwords.words("spanish")
    except LookupError:
        nltk.download("stopwords")


def load_spacy_es():
    """Loads spaCy Spanish model; exits with a helpful hint if missing."""
    try:
        return spacy.load("es_core_news_sm", exclude=["ner"])
    except OSError:
        sys.exit(
            "spaCy model 'es_core_news_sm' not found.\n"
            "Install it with: python -m spacy download es_core_news_sm"
        )


def read_texts(folder):
    """Reads all .txt files from a folder and returns (texts, filenames)."""
    if not os.path.isdir(folder):
        sys.exit(f"folder not found: {folder}")
    texts, names = [], []
    for fname in sorted(os.listdir(folder)):
        if fname.lower().endswith(".txt"):
            path = os.path.join(folder, fname)
            with open(path, "r", encoding="utf-8") as f:
                texts.append(f.read())
                names.append(fname)
    if not texts:
        sys.exit(f"no .txt files found in: {folder}")
    return texts, names


def lemmatize_spanish(doc_text, nlp):
    """
    Lemmatizes Spanish text and keeps only alphabetic tokens.
    Returns a space-joined string of lemmas in lowercase.
    """
    doc = nlp(doc_text)
    return " ".join(t.lemma_.lower() for t in doc if t.is_alpha)


def build_stopwords():
    """Builds a Spanish stopword set, extended with frequent filler words."""
    base = set(stopwords.words("spanish"))
    custom = {
        "presidenta","claudia","sheinbaum","pardo","pregunta","entonces","spi","vamos","va",
        "gracias","mil","aqui","todas","hoy","bueno","ver","dijo","dice","señora","señor",
        "señores","señorita","mexico","méxico","palabras","palabra","gobierno","nacional",
        "presidente","presidencia","usted","ustedes","nosotros","nosotras","ellos","ellas",
        "ella","él","ahora","también","así","aquí","allí","allá","siempre","nunca","vez",
        "veces","puede","pueden","puedo","puedes","hacer","hacen","hizo","hace","hacemos",
        "hacia","donde","cuando","porque","para","pero","aunque","mientras","después","antes",
        "durante","sobre","entre","cada","otro","otra","otros","otras","mucho","muchos",
        "muchas","poco","pocos","pocas","gran","grande","mayor","menor","nuevo","nueva",
        "nuevos","nuevas","primer","primera","primeros","primeras","segundo","segunda",
        "segundos","segundas","día","días","año","años","mes","meses","momento","momentos",
        "parte","partes","forma","formas","tipo","tipos","caso","casos","ejemplo","ejemplos",
        "tema","temas","lugar","lugares","persona","personas","manera","maneras","nivel",
        "niveles","país","países","ciudad","ciudades","estado","municipio",
        "municipios","zona","zonas","región","regiones","punto","puntos","fin","fines",
        "inicio","inicios","principio","principios","final","finales","total","totales",
        "semana","semanas","hora","horas","minuto","minutos","segundo","segundos","sí","ahí",
        "poder","ser","soy","eres","es","somos","son","cómo","cuándo","dónde","por qué",
        "para qué","además","mismo","misma","mismos","mismas","van","vienen","pues","venir",
        "si","importante","importantes","decir","diciendo","dicho","ciento","bien","tener",
        "dos","tres","cuatro","cinco","seis","siete","ocho","nueve","diez","sino","buenos",
        "buenas","solo","ayer","todavía","creo","da","pueda","millones","tiempo","ir","algún",
        "alguna","sido","sé","interlocutor","interlocutora", "haber", "dar", "moderadora",
        "alguno", "alguna", "algunos", "algunas", "cosa", "cosas", "querer", "quería", "saber",
        "asistente", "seguir", "hablar", "primero", "llegar"
        }
    return base.union(custom)


def top_keywords(texts_subset, stopset, n_keywords=10, max_features=10000):
    """
    Fits a TF-IDF vectorizer on a list of texts and returns top (term, score) pairs.
    Averages TF-IDF across documents to get a single importance score per term.
    """
    if not texts_subset:
        return [], []
    vec = TfidfVectorizer(
        max_features=max_features,
        stop_words=list(stopset),
        ngram_range=(1, 2)  # unigrams + bigrams
    )
    X = vec.fit_transform(texts_subset)
    scores = np.asarray(X.mean(axis=0)).ravel()
    terms = np.array(vec.get_feature_names_out())
    k = min(n_keywords, len(terms))
    idx = scores.argsort()[::-1][:k]
    return terms[idx], scores[idx]


# ----------------------------- main pipeline -----------------------------

def main():
    # 1) ensure resources exist
    ensure_nltk_stopwords()
    nlp = load_spacy_es()
    stopset = build_stopwords()

    # 2) read transcripts
    texts, filenames = read_texts(transcripts_folder)

    # 3) build sentence embeddings (on raw texts)
    print(f"loading embedding model: {embedding_model}")
    model = SentenceTransformer(embedding_model)
    embeddings = model.encode(
        texts,
        normalize_embeddings=True,
        show_progress_bar=True
    )

    # 4) cluster embeddings into topics
    kmeans = KMeans(n_clusters=num_topics, random_state=seed, n_init="auto")
    labels = kmeans.fit_predict(embeddings)

    # 5) lemmatize texts for cleaner keyword extraction
    print("lemmatizing texts for TF-IDF keywords...")
    lemmas = [lemmatize_spanish(t, nlp) for t in texts]

    # 6) group transcript indices by cluster
    groups = defaultdict(list)
    for i, lab in enumerate(labels):
        groups[lab].append(i)

    # 7) report per topic + show keywords
    for topic_id in range(num_topics):
        idxs = groups.get(topic_id, [])
        print(f"\n=== topic {topic_id + 1} ===")
        print(f"transcripts in topic: {len(idxs)}")

        if not idxs:
            print("no transcripts assigned to this topic.")
            continue

        # keyword extraction uses lemmatized versions
        topic_lemmas = [lemmas[i] for i in idxs]
        terms, scores = top_keywords(
            topic_lemmas,
            stopset=stopset,
            n_keywords=top_k_keywords,
            max_features=max_tfidf_features
        )

        # print keywords
        if len(terms) > 0:
            print("top keywords:")
            for term, sc in zip(terms, scores):
                print(f"  {term}: {sc:.4f}")

        # print short sample from a representative transcript
        sample_idx = idxs[0]
        sample_excerpt = texts[sample_idx][:300].replace("\n", " ")
        print("sample excerpt:")
        print(sample_excerpt)

    # 8) Make simple keyword bar plots per topic
    if save_figs and not os.path.isdir(fig_dir):
        os.makedirs(fig_dir, exist_ok=True)

    for topic_id in range(num_topics):
        idxs = groups.get(topic_id, [])
        if not idxs:
            continue

        topic_lemmas = [lemmas[i] for i in idxs]
        terms, scores = top_keywords(
            topic_lemmas,
            stopset=stopset,
            n_keywords=top_k_keywords,
            max_features=max_tfidf_features
        )
        if len(terms) == 0:
            continue

        plt.figure(figsize=(8, 4))
        # reverse so the highest bar appears at the top
        plt.barh(terms[::-1], scores[::-1])
        plt.title(f"Top keywords — topic {topic_id + 1}")
        plt.xlabel("mean TF-IDF")
        plt.tight_layout()

        if save_figs:
            out_path = os.path.join(fig_dir, f"topic_{topic_id + 1}_keywords.png")
            plt.savefig(out_path, dpi=150)
            print(f"saved chart: {out_path}")
            plt.close()
        else:
            plt.show()


if __name__ == "__main__":
    main()
