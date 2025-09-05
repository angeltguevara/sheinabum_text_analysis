import os
import matplotlib.pyplot as plt
from matplotlib.ticker import MultipleLocator

# --- Define terms ---
amlo_terms = [
    "Andrés Manuel",
    "López Obrador",
    "Andrés Manuel López Obrador",
]
trump_terms = [
    "Presidente Trump",
    "Donald Trump",
    "Trump",
]

all_terms = amlo_terms + trump_terms

transcripts_folder = "transcriptions"

# --- Accurate mention counting ---
term_counts = {term: 0 for term in all_terms}

for filename in os.listdir(transcripts_folder):
    if filename.endswith(".txt"):
        with open(os.path.join(transcripts_folder, filename), "r", encoding="utf-8") as f:
            text = f.read()
            # AMLO full name
            amlo_full_count = text.count("Andrés Manuel López Obrador")
            term_counts["Andrés Manuel López Obrador"] += amlo_full_count
            # Remove full name before counting parts
            text_no_amlo_full = text.replace("Andrés Manuel López Obrador", "")
            term_counts["Andrés Manuel"] += text_no_amlo_full.count("Andrés Manuel")
            term_counts["López Obrador"] += text_no_amlo_full.count("López Obrador")
            # Trump full names
            term_counts["Presidente Trump"] += text.count("Presidente Trump")
            term_counts["Donald Trump"] += text.count("Donald Trump")
            # Remove full names before counting "Trump"
            text_no_trump_full = text.replace("Presidente Trump", "").replace("Donald Trump", "")
            term_counts["Trump"] += text_no_trump_full.count("Trump")

# --- Print total mentions ---
print("\nTotal mentions of each term:")
for term, count in term_counts.items():
    print(f"{term}: {count}")

# --- Bar plot of mentions ---
plt.figure(figsize=(10, 5))
plt.bar(term_counts.keys(), term_counts.values(), color='skyblue')
plt.xticks(rotation=45, ha='right')
plt.ylabel("Mentions")
plt.title("Frequency of Selected Terms in Speeches")
plt.tight_layout()
plt.show()

# --- Count transcripts mentioning AMLO/Trump ---
amlo_transcript_count = 0
trump_transcript_count = 0
total_transcripts = 0

for filename in os.listdir(transcripts_folder):
    if filename.endswith(".txt"):
        total_transcripts += 1
        with open(os.path.join(transcripts_folder, filename), "r", encoding="utf-8") as f:
            text = f.read()
            if any(term in text for term in amlo_terms):
                amlo_transcript_count += 1
            if any(term in text for term in trump_terms):
                trump_transcript_count += 1

# --- Bar plot: transcripts mentioning AMLO/Trump ---
labels = ["AMLO", "Trump"]
counts = [amlo_transcript_count, trump_transcript_count]

plt.figure(figsize=(8, 6))
plt.bar(labels, counts, color=['royalblue', 'orange'])
plt.ylabel("Frequency",fontsize=12, fontname='Georgia')
plt.yticks(fontsize=12, fontname='Georgia')
plt.gca().spines['right'].set_visible(False)
plt.gca().spines['top'].set_visible(False)
plt.gca().spines['left'].set_linewidth(1.2)
plt.gca().spines['bottom'].set_linewidth(1.2)
plt.grid(axis='y', color='gray', linestyle='--', linewidth=0.5, alpha=0.3)
plt.title("Mentions of AMLO and Trump",fontsize=16, fontweight='bold', fontname='Georgia', loc='left', pad=25)
plt.text(0, 1.01, "President Sheinbaum conferences and addresses, 2024–2025",
         fontsize=14, color='gray', va='bottom', ha='left',
         transform=plt.gca().transAxes, fontname='Georgia')
plt.tight_layout()
plt.show()


# --- Split by transcript type ---
counts_by_type = {
    "Conferencia": {"AMLO": 0, "Trump": 0, "total": 0},
    "Other": {"AMLO": 0, "Trump": 0, "total": 0}
}

for filename in os.listdir(transcripts_folder):
    if filename.endswith(".txt"):
        transcript_type = "Conferencia" if "Conferencia de prensa de la presidenta" in filename else "Other"
        counts_by_type[transcript_type]["total"] += 1
        with open(os.path.join(transcripts_folder, filename), "r", encoding="utf-8") as f:
            text = f.read()
            if any(term in text for term in amlo_terms):
                counts_by_type[transcript_type]["AMLO"] += 1
            if any(term in text for term in trump_terms):
                counts_by_type[transcript_type]["Trump"] += 1

# --- Side-by-side horizontal bar plots ---
labels = ["AMLO", "Trump"]
conference_counts = [counts_by_type["Conferencia"]["AMLO"], counts_by_type["Conferencia"]["Trump"]]
other_counts = [counts_by_type["Other"]["AMLO"], counts_by_type["Other"]["Trump"]]

fig, axes = plt.subplots(1, 2, figsize=(15, 8), sharey=False)

# Conference plot
axes[0].barh(labels[::-1], conference_counts[::-1], color=['skyblue', 'orange'])
axes[0].set_title("Morning Press Conferences", fontsize=16, fontweight='bold', fontname='Georgia', loc='left', pad=25)
axes[0].set_xlabel("Number of transcripts", fontsize=12, fontname='Georgia')
axes[0].xaxis.set_major_locator(MultipleLocator(25))
axes[0].set_xticklabels([str(int(x)) for x in axes[0].get_xticks()], fontsize=12, fontname='Georgia')
axes[0].set_yticks(range(len(labels)))
axes[0].set_yticklabels(labels[::-1], fontsize=12, fontname='Georgia')
axes[0].spines['top'].set_visible(False)
axes[0].spines['right'].set_visible(False)
axes[0].spines['left'].set_linewidth(1.2)
axes[0].spines['bottom'].set_linewidth(1.2)
axes[0].grid(axis='x', color='gray', linestyle='--', linewidth=0.5, alpha=0.3)

# Other plot
axes[1].barh(labels[::-1], other_counts[::-1], color=['skyblue', 'orange'])
axes[1].set_title("Other Presidential Addresses", fontsize=16, fontweight='bold', fontname='Georgia', loc='left', pad=25)
axes[1].set_xlabel("Number of transcripts", fontsize=12, fontname='Georgia')
axes[1].xaxis.set_major_locator(MultipleLocator(25))
axes[1].set_xticklabels([str(int(x)) for x in axes[1].get_xticks()], fontsize=12, fontname='Georgia')
axes[1].set_yticks(range(len(labels)))
axes[1].set_yticklabels(labels[::-1], fontsize=12, fontname='Georgia')
axes[1].spines['top'].set_visible(False)
axes[1].spines['right'].set_visible(False)
axes[1].spines['left'].set_linewidth(1.2)
axes[1].spines['bottom'].set_linewidth(1.2)
axes[1].grid(axis='x', color='gray', linestyle='--', linewidth=0.5, alpha=0.3)
plt.subplots_adjust(top=0.8, left=0.08, right=0.95)
plt.suptitle("Mentions of AMLO and Trump",
             fontsize=18, fontweight='bold', fontname='Georgia',
             x=0.08, y=0.97, ha='left')

fig.text(0.1, 0.91,
        "President Sheinbaum conferences and addresses, 2024–2025",
         fontsize=14, color='gray', va='bottom', ha='left', fontname='Georgia')


#plt.tight_layout()
plt.show()


# --- Print transcript counts ---
conferencia_count = counts_by_type["Conferencia"]["total"]
other_count = counts_by_type["Other"]["total"]
print(f"\nConferencia de prensa transcripts: {conferencia_count}")
print(f"Other transcripts: {other_count}")
print(f"Total transcripts: {conferencia_count + other_count}")