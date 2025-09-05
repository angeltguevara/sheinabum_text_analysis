# Load necessary libraries
import os
import spacy
import nltk
from nltk.corpus import stopwords
from nltk.util import bigrams
from collections import Counter
import matplotlib.pyplot as plt
from wordcloud import WordCloud
from matplotlib import font_manager
from matplotlib.colors import LinearSegmentedColormap
import numpy as np

plt.rcParams['font.family'] = 'Georgia'

nltk.download('stopwords')

transcripts_folder = "transcriptions"
tokens_folder = "filtered_tokens"
os.makedirs(tokens_folder, exist_ok=True)

nlp = spacy.load("es_core_news_sm")

spanish_stopwords = set(stopwords.words('spanish'))
custom_stopwords = {
    "presidenta", "claudia", "sheinbaum", "pardo", "pregunta", "preguntarle", "entonces",
    "spi", "vamos", "va", "gracias", "mil", "aqui", "todas", "hoy", "bueno", "ver",
    "dijo", "dice", "señora", "señor", "señores", "señorita", "mexico", "méxico",
    "palabras", "palabra", "gobierno", "nacional", "presidente", "presidencia",
    "usted", "ustedes", "nosotros", "nosotras", "ellos", "ellas", "ella", "él",
    "ahora", "también", "así", "aquí", "allí", "allá", "siempre", "nunca", "vez",
    "veces", "puede", "pueden", "puedo", "puedes", "hacer", "hacen", "hizo",
    "hace", "hacemos", "hacia", "donde", "cuando", "porque", "para",
    "pero", "aunque", "mientras", "después", "antes", "durante", "sobre", "entre",
    "cada", "otro", "otra", "otros", "otras", "mucho", "muchos", "muchas", "poco",
    "pocos", "pocas", "gran", "grande", "mayor", "menor", "nuevo", "nueva",
    "nuevos", "nuevas", "primer", "primera", "primeros", "primeras", "segundo",
    "segunda", "segundos", "segundas", "día", "días", "año", "años", "mes", "meses",
    "momento", "momentos", "parte", "partes", "forma", "formas", "tipo", "tipos",
    "caso", "casos", "ejemplo", "ejemplos", "tema", "temas", "lugar", "lugares",
    "persona", "personas", "manera", "maneras", "nivel", "niveles", "país", "países",
    "ciudad", "ciudades", "estado", "municipio", "municipios", "zona",
    "zonas", "región", "regiones", "punto", "puntos", "fin", "fines", "inicio",
    "inicios", "principio", "principios", "final", "finales", "total", "totales",
    "semana", "semanas", "hora", "horas", "minuto", "minutos", "segundo", "segundos", "sí", "ahí", "poder",
    "ser", "soy", "eres", "es", "somos", "son", "cómo", "cuándo", "dónde", "por qué", "para qué",
    "además", "mismo", "misma", "mismos", "mismas", "van", "vienen", "pues", "venir", "si",
    "importante", "importantes", "decir", "diciendo", "dicho", "ciento", "bien", "tener", "dos", "tres",
    "cuatro", "cinco", "seis", "siete", "ocho", "nueve", "diez", "sino", "buenos", "buenas",
    "solo", "ayer", "todavía", "creo", "da", "pueda", "millones", "tiempo", "ir", "algún", "alguna", "sido", "sé",
    "incluso"
}
all_stopwords = spanish_stopwords.union(custom_stopwords)

def unigrams_and_bigrams(tokens):
    uni = tokens
    bi = [" ".join(bg) for bg in bigrams(tokens)]
    return uni + bi

# Process each transcript and save filtered tokens
all_tokens = []
for filename in os.listdir(transcripts_folder):
    if filename.endswith(".txt"):
        filepath = os.path.join(transcripts_folder, filename)
        with open(filepath, "r", encoding="utf-8") as f:
            text = f.read()
            doc = nlp(text)
            tokens = [token.text.lower() for token in doc if token.is_alpha]
            filtered_tokens = [token for token in tokens if token not in all_stopwords]
            token_file = os.path.join(tokens_folder, filename.replace(".txt", "_tokens.txt"))
            with open(token_file, "w", encoding="utf-8") as tf:
                tf.write('\n'.join(filtered_tokens))
            all_tokens.extend(filtered_tokens)


# Collect all tokens from the saved filtered tokens files
all_tokens = []
for filename in os.listdir(tokens_folder):
    if filename.endswith("_tokens.txt"):
        filepath = os.path.join(tokens_folder, filename)
        with open(filepath, "r", encoding="utf-8") as f:
            tokens = f.read().splitlines()  # each line is one token
            all_tokens.extend(tokens)


# --- Top 20 for all transcripts (unigrams + bigrams) ---
terms_all = unigrams_and_bigrams(all_tokens)
freq_all = Counter(terms_all)
most_common_all = freq_all.most_common(20)
words_all = [word for word, count in most_common_all]
counts_all = [count for word, count in most_common_all]

plt.figure(figsize=(12, 6))
plt.bar(words_all, counts_all, color='skyblue', width=0.6)
plt.xticks(rotation=45, ha='right', fontsize=12)
plt.yticks(fontsize=12)
plt.title("20 Most Frequent Words", fontsize=22, loc='left', pad=30, fontweight='bold')
plt.text(0, max(counts_all)*1.05, "President Sheinbaum conferences and addresses, 2024–2025",
         fontsize=14, color='gray', va='bottom', ha='left')
plt.xlabel("")
plt.ylabel("Frequency", fontsize=14)
plt.gca().spines['top'].set_visible(False)
plt.gca().spines['right'].set_visible(False)
plt.gca().spines['left'].set_linewidth(1.2)
plt.gca().spines['bottom'].set_linewidth(1.2)
plt.grid(axis='y', color='gray', linestyle='--', linewidth=0.5, alpha=0.3)
plt.tight_layout()
plt.show()

# --- Top 20 for conferences and other addresses ---
tokens_conferencia = []
tokens_other = []
for filename in os.listdir(tokens_folder):
    if filename.endswith("_tokens.txt"):
        with open(os.path.join(tokens_folder, filename), "r", encoding="utf-8") as f:
            file_tokens = [line.strip() for line in f if line.strip()]
        if "Conferencia de prensa de la presidenta" in filename:
            tokens_conferencia.extend(file_tokens)
        else:
            tokens_other.extend(file_tokens)

terms_conferencia = unigrams_and_bigrams(tokens_conferencia)
terms_other = unigrams_and_bigrams(tokens_other)
freq_conf = Counter(terms_conferencia)
freq_other = Counter(terms_other)

most_common_conf = freq_conf.most_common(20)
words_conf = [word for word, count in most_common_conf]
counts_conf = [count for word, count in most_common_conf]

most_common_other = freq_other.most_common(20)
words_other = [word for word, count in most_common_other]
counts_other = [count for word, count in most_common_other]

fig, axes = plt.subplots(1, 2, figsize=(18, 7), sharey=False)

axes[0].bar(words_conf, counts_conf, color='royalblue', width=0.6)
axes[0].set_title("Morning Press Conferences",
                  fontsize=18, fontweight='bold', fontname='Georgia',
                  loc='left', pad=12)
axes[0].set_xticks(range(len(words_conf)))
axes[0].set_xticklabels(words_conf, rotation=45, ha='right',
                        fontsize=12, fontname='Georgia')
axes[0].set_ylabel("Frequency", fontsize=14, fontname='Georgia')
for side in ['top', 'right']: axes[0].spines[side].set_visible(False)
axes[0].spines['top'].set_visible(False)
axes[0].spines['right'].set_visible(False)
axes[0].spines['left'].set_linewidth(1.2)
axes[0].spines['bottom'].set_linewidth(1.2)
axes[0].grid(axis='y', color='gray', linestyle='--', linewidth=0.5, alpha=0.3)

axes[1].bar(words_other, counts_other, color='orange', width=0.6)
axes[1].set_title("Other Addresses",
                  fontsize=18, fontweight='bold', fontname='Georgia',
                  loc='left', pad=12)
axes[1].set_xticks(range(len(words_other)))
axes[1].set_xticklabels(words_other, rotation=45, ha='right',
                        fontsize=12, fontname='Georgia')
for side in ['top', 'right']: axes[1].spines[side].set_visible(False)
axes[1].spines['top'].set_visible(False)
axes[1].spines['right'].set_visible(False)
axes[1].spines['left'].set_linewidth(1.2)
axes[1].spines['bottom'].set_linewidth(1.2)
axes[1].grid(axis='y', color='gray', linestyle='--', linewidth=0.5, alpha=0.3)

fig.subplots_adjust(top=0.78, left=0.07, right=0.97, bottom=0.15)

# Left edge of the axes area is at x = 0.07 (same as left in subplots_adjust)
left_edge = 0.07
fig.suptitle("20 Most Frequent Words",
             fontsize=22, fontweight='bold', fontname='Georgia',
             x=left_edge, ha='left', y=0.96)
fig.text(left_edge, 0.88,
         "President Sheinbaum conferences and addresses, 2024–2025",
         fontsize=14, color='gray', va='bottom', ha='left', fontname='Georgia')

plt.show()


# --- Wordcloud for all transcripts ---
font_path = font_manager.findfont("Georgia")
blues = plt.get_cmap('Blues')
colors = blues(np.linspace(0.2, 0.7, 25))
custom_blues = LinearSegmentedColormap.from_list('custom_blues', colors)

wordcloud = WordCloud(
    width=1000,
    height=600,
    background_color='white',
    colormap=custom_blues,
    max_words=100,
    collocations=False,
    font_path=font_path
).generate_from_frequencies(freq_all)

plt.figure(figsize=(15, 8))
plt.imshow(wordcloud, interpolation='bilinear')
plt.axis('off')
plt.title("100 Most Frequent Words Cloud", fontsize=22, loc='left', pad=60, fontweight='bold', fontname='Georgia')
plt.text(0, 1.08, "President Sheinbaum conferences and addresses, 2024–2025",
         fontsize=14, color='gray', va='bottom', ha='left', transform=plt.gca().transAxes, fontname='Georgia')
plt.figtext(0.5, -0.05, "Fuente: Análisis de discursos presidenciales. Elaboración propia.",
            wrap=True, horizontalalignment='center', fontsize=11, color='gray', fontname='Georgia')
plt.tight_layout()
plt.show()