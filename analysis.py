
# Activate virtual environment and install required packages
# paste in terminal
# source "/Users/angeltorresguevara/Library/CloudStorage/Dropbox/Essex/Summer School 2025/Assignment 2/.venv/bin/activate"


# Import necessary libraries
import os  # For file and directory operations
import re  # For regular expressions
import csv  # For writing CSV files
import matplotlib.pyplot as plt

# 1. Set the folder where transcripts are saved
transcripts_folder = "transcriptions"

# 2. Improved pattern: all uppercase at the start, ending with :, –, or .
speaker_pattern = re.compile(r'^([A-ZÁÉÍÓÚÑÜ\s,\.]+?)[\:\-\.]', re.MULTILINE)  # Regex to match speaker names at the start of a line

# 3. Collect speakers from all transcripts
all_speakers = set()  # Set to store unique speakers

for filename in os.listdir(transcripts_folder):  # Iterate over all files in the transcripts folder
    if filename.endswith(".txt"):  # Only process text files
        filepath = os.path.join(transcripts_folder, filename)  # Construct the full file path
        with open(filepath, "r", encoding="utf-8") as f:  # Open the file for reading
            text = f.read()  # Read the entire file content
            paragraphs = text.split('\n')  # Split into paragraphs or lines
            for para in paragraphs:  # Iterate over each paragraph/line
                match = speaker_pattern.match(para.strip())  # Find matches with the speaker pattern
                if match:  # If a match is found
                    cleaned = match.group(1).strip(" ,.-:")  # Clean up the matched speaker name
                    if len(cleaned.split()) > 1 and len(cleaned) > 5:  # Only consider names with more than 5 characters and more than one word
                        all_speakers.add(cleaned)  # Add the cleaned speaker name to the set

print("Speakers found:")  # Print header for unique speakers
for speaker in sorted(all_speakers):  # Iterate over sorted unique speakers
    print(speaker)  # Print each speaker

# 4. Dictionary to count in how many transcripts each speaker appears
speaker_transcript_count = {}  # Dictionary to store speaker counts

for filename in os.listdir(transcripts_folder):  # Iterate over all files in the transcripts folder
    if filename.endswith(".txt"):  # Only process text files
        filepath = os.path.join(transcripts_folder, filename)  # Construct full file path
        with open(filepath, "r", encoding="utf-8") as f:  # Open the file for reading
            text = f.read()  # Read the entire file content
            paragraphs = text.split('\n')  # Split into paragraphs
            speakers_in_this_file = set()  # Set to collect speakers found in this file
            for para in paragraphs:  # Iterate over each paragraph
                match = speaker_pattern.match(para.strip())  # Find matches with the speaker pattern
                if match:  # If a match is found
                    cleaned = match.group(1).strip(" ,.-:")  # Clean up the matched speaker name
                    if len(cleaned.split()) > 1 and len(cleaned) > 5:  # Only consider names with more than 5 characters and more than one word
                        speakers_in_this_file.add(cleaned)  # Add the cleaned speaker name to the set for this file
            for speaker in speakers_in_this_file:  # Iterate over each speaker found in this file
                speaker_transcript_count[speaker] = speaker_transcript_count.get(speaker, 0) + 1  # Increment count for this speaker

print("Speaker appearance count (number of transcripts):")  # Print header for speaker counts
for speaker, count in sorted(speaker_transcript_count.items(), key=lambda x: x[1], reverse=True):  # Sort by count descending
    print(f"{speaker}: {count}")  # Print each speaker and their count

# 5. Save the speaker appearance counts to a CSV file
with open("speaker_counts.csv", "w", newline='', encoding="utf-8") as csvfile:  # Open CSV file for writing
    writer = csv.writer(csvfile, delimiter=';')  # Create a CSV writer object
    writer.writerow(["Speaker", "Transcript Count"])  # Write header row
    for speaker, count in sorted(speaker_transcript_count.items(), key=lambda x: x[1], reverse=True):  # Sort and iterate
        writer.writerow([speaker, count])  # Write each speaker and their count



# 1. Load speaker normalization mapping from CSV
mapping_file = "speaker_counts_clean.csv"  # Mapping file
variant_to_canonical = {}  # Dictionary to map variants to canonical names

with open(mapping_file, newline='', encoding='utf-8-sig') as f:  # Open the mapping CSV with utf-8-sig to handle BOM
    reader = csv.DictReader(f, delimiter=';')  # Read as dictionary
    # print(reader.fieldnames)  # Uncomment to debug fieldnames if needed
    for row in reader:
        canonical = row['name_correct'].strip()
        for key in row:
            if key != 'name_correct' and row[key].strip():
                variant = row[key].strip()
                variant_to_canonical[variant] = canonical


# 2. Set the folder where transcripts are saved
transcripts_folder = "transcriptions"

# 3. Improved pattern: all uppercase at the start, ending with :, –, or .
speaker_pattern = re.compile(r'^([A-ZÁÉÍÓÚÑÜ\s,\.]+?)[\:\-\.]', re.MULTILINE)

# 4. Collect speakers from all transcripts (normalized)
all_speakers = set()

for filename in os.listdir(transcripts_folder):
    if filename.endswith(".txt"):
        filepath = os.path.join(transcripts_folder, filename)
        with open(filepath, "r", encoding="utf-8") as f:
            text = f.read()
            paragraphs = text.split('\n')
            for para in paragraphs:
                match = speaker_pattern.match(para.strip())
                if match:
                    cleaned = match.group(1).strip(" ,.-:")
                    if len(cleaned.split()) > 1 and len(cleaned) > 5:
                        canonical = variant_to_canonical.get(cleaned, cleaned)
                        all_speakers.add(canonical)

print("Speakers found:")
for speaker in sorted(all_speakers):
    print(speaker)

# 5. Dictionary to count in how many transcripts each speaker appears (normalized)
speaker_transcript_count = {}

for filename in os.listdir(transcripts_folder):
    if filename.endswith(".txt"):
        filepath = os.path.join(transcripts_folder, filename)
        with open(filepath, "r", encoding="utf-8") as f:
            text = f.read()
            paragraphs = text.split('\n')
            speakers_in_this_file = set()
            for para in paragraphs:
                match = speaker_pattern.match(para.strip())
                if match:
                    cleaned = match.group(1).strip(" ,.-:")
                    if len(cleaned.split()) > 1 and len(cleaned) > 5:
                        canonical = variant_to_canonical.get(cleaned, cleaned)
                        speakers_in_this_file.add(canonical)
            for speaker in speakers_in_this_file:
                speaker_transcript_count[speaker] = speaker_transcript_count.get(speaker, 0) + 1

print("Speaker appearance count (number of transcripts):")
for speaker, count in sorted(speaker_transcript_count.items(), key=lambda x: x[1], reverse=True):
    print(f"{speaker}: {count}")

# 6. Save the speaker appearance counts to a CSV file
with open("speaker_counts_final.csv", "w", newline='', encoding="utf-8") as csvfile:
    writer = csv.writer(csvfile, delimiter=';')
    writer.writerow(["Speaker", "Transcript Count"])
    for speaker, count in sorted(speaker_transcript_count.items(), key=lambda x: x[1], reverse=True):
        writer.writerow([speaker, count])


# Plot the 10 most frequent speakers excluding the president.
# Filter the president's name.

# Define the canonical name for the president to exclude
president_names = {"CLAUDIA SHEINBAUM PARDO"}
other_names = {"VOZ DE MUJER", "VOZ DE HOMBRE", "VOZ EN OFF", "VOZ EN OFF (FEMENINA)", "VOZ EN OFF (MASCULINA)"}

# Filter out the president from the speaker count
filtered_speakers = [(speaker, count) for speaker, count in speaker_transcript_count.items() if speaker not in president_names and speaker not in other_names]

# Get the 10 most frequent (non-president) speakers
top10 = sorted(filtered_speakers, key=lambda x: x[1], reverse=True)[:10]
speakers = [speaker for speaker, count in top10]
counts = [count for speaker, count in top10]

# Split speaker names after commas for better readability in the plot
speakers_wrapped = [speaker.replace(",", ",\n") for speaker in speakers]

# Plot 10 most frequent speakers
plt.figure(figsize=(12, 8))
bars = plt.barh(speakers_wrapped[::-1], counts[::-1], color='skyblue')
plt.xlabel("Number of appearances", fontsize=12, fontname='Georgia')
plt.xticks(fontsize=12, fontname='Georgia')
plt.yticks(fontsize=12, fontname='Georgia')
plt.gca().spines['top'].set_visible(False)
plt.gca().spines['right'].set_visible(False)
plt.gca().spines['left'].set_linewidth(1.2)
plt.gca().spines['bottom'].set_linewidth(1.2)
plt.grid(axis='x', color='gray', linestyle='--', linewidth=0.5, alpha=0.3)
plt.title("10 Most Frequent Speakers", fontsize=22, fontweight='bold', fontname='Georgia', loc='left', pad=25)
plt.text(0, 1.0, "President Sheinbaum conferences and addresses, 2024–2025",
         fontsize=14, color='gray', va='bottom', ha='left',
         transform=plt.gca().transAxes, fontname='Georgia')
plt.tight_layout()
plt.subplots_adjust(left=0.35)  # Adjust left margin after tight_layout
plt.show()

# Plot side-by-side horizontal bar charts for the 10 most frequent speakers in two categories:
# "Conferencia de prensa de la presidenta" and other types of transcripts.
# Dictionaries to count speaker appearances by transcript type
conference_counts = {}
other_counts = {}

for filename in os.listdir(transcripts_folder):
    if filename.endswith(".txt"):
        transcript_type = "Conferencia" if "Conferencia de prensa de la presidenta" in filename else "Other"
        filepath = os.path.join(transcripts_folder, filename)
        with open(filepath, "r", encoding="utf-8") as f:
            text = f.read()
            paragraphs = text.split('\n')
            speakers_in_this_file = set()
            for para in paragraphs:
                match = speaker_pattern.match(para.strip())
                if match:
                    cleaned = match.group(1).strip(" ,.-:")
                    if len(cleaned.split()) > 1 and len(cleaned) > 5:
                        canonical = variant_to_canonical.get(cleaned, cleaned)
                        if canonical not in president_names and canonical not in other_names:
                            speakers_in_this_file.add(canonical)
            # Count appearances for each speaker in this transcript type
            for speaker in speakers_in_this_file:
                if transcript_type == "Conferencia":
                    conference_counts[speaker] = conference_counts.get(speaker, 0) + 1
                else:
                    other_counts[speaker] = other_counts.get(speaker, 0) + 1

# Get top 10 speakers for each type
top10_conference = sorted(conference_counts.items(), key=lambda x: x[1], reverse=True)[:10]
top10_other = sorted(other_counts.items(), key=lambda x: x[1], reverse=True)[:10]

speakers_conf = [speaker for speaker, count in top10_conference]
counts_conf = [count for speaker, count in top10_conference]
speakers_other = [speaker for speaker, count in top10_other]
counts_other = [count for speaker, count in top10_other]

speakers_conf_wrapped = [speaker.replace(",", ",\n") for speaker in speakers_conf]
speakers_other_wrapped = [speaker.replace(",", ",\n") for speaker in speakers_other]

# Plot side-by-side horizontal bar charts
fig, axes = plt.subplots(1, 2, figsize=(18, 8), sharey=False)

axes[0].barh(speakers_conf_wrapped[::-1], counts_conf[::-1], color='royalblue')
axes[0].set_title("Morning Press Conferences", fontsize=16, fontweight='bold', fontname='Georgia', loc='left', pad=25)
axes[0].set_xlabel("Number of appearances", fontsize=12, fontname='Georgia')
axes[0].set_xticks(axes[0].get_xticks())
axes[0].set_xticklabels([str(int(x)) for x in axes[0].get_xticks()], fontsize=12, fontname='Georgia')
axes[0].set_yticks(range(len(speakers_conf_wrapped[::-1])))
axes[0].set_yticklabels(speakers_conf_wrapped[::-1], fontsize=12, fontname='Georgia')
axes[0].spines['top'].set_visible(False)
axes[0].spines['right'].set_visible(False)
axes[0].spines['left'].set_linewidth(1.2)
axes[0].spines['bottom'].set_linewidth(1.2)
axes[0].grid(axis='x', color='gray', linestyle='--', linewidth=0.5, alpha=0.3)

axes[1].barh(speakers_other_wrapped[::-1], counts_other[::-1], color='orange')
axes[1].set_title("Other Presidential Addresses", fontsize=16, fontweight='bold', fontname='Georgia', loc='left', pad=25)
axes[1].set_xlabel("Number of appearances", fontsize=12, fontname='Georgia')
axes[1].set_xticks(axes[1].get_xticks())
axes[1].set_xticklabels([str(int(x)) for x in axes[1].get_xticks()], fontsize=12, fontname='Georgia')
axes[1].set_yticks(range(len(speakers_other_wrapped[::-1])))
axes[1].set_yticklabels(speakers_other_wrapped[::-1], fontsize=12, fontname='Georgia')
axes[1].spines['top'].set_visible(False)
axes[1].spines['right'].set_visible(False)
axes[1].spines['left'].set_linewidth(1.2)
axes[1].spines['bottom'].set_linewidth(1.2)
axes[1].grid(axis='x', color='gray', linestyle='--', linewidth=0.5, alpha=0.3)

# Main title (left aligned)
fig.text(0.07, 0.97, "10 Most Frequent Speakers",
         fontsize=22, fontweight='bold', fontname='Georgia',
         ha='left', va='top')

# Subtitle (left aligned, slightly below title)
fig.text(0.07, 0.93, "President Sheinbaum conferences and addresses, 2024–2025",
         fontsize=14, color='gray', fontname='Georgia',
         ha='left', va='top')

plt.tight_layout()
plt.subplots_adjust(top=0.80, left=0.35, right=0.95)
plt.show()