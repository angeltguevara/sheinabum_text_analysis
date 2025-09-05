Project: Text Analysis of Claudia Sheinbaum’s Presidential Addresses (2024–2025)
================================================================================

Overview
--------
This project applies computational text analysis to the public addresses and morning press conferences of President Claudia Sheinbaum during her first year in office (2024–2025). 
The goal is to identify recurring themes, the most frequently used terms, the presence of key political figures in the discourse, and the participation of cabinet members and other speakers.

The analysis combines word frequency counts, visualizations, and topic modeling techniques to provide an overview of the president’s rhetoric and communication strategies.

Methodology
-----------
1. Data Collection
   - Transcripts of presidential press conferences and official addresses were compiled.

2. Preprocessing
   - Tokenization, stopword removal, and normalization of the text were applied.
   - Spanish-language linguistic filters were used to ensure accurate results.

3. Word Frequency Analysis
   - Counts of the most frequent words across the entire corpus.
   - Comparisons between morning press conferences and other addresses.

4. Word Clouds
   - Visual representation of the 100 most frequent words.

5. Mentions of Political Figures
   - Specific tracking of the names AMLO (Andrés Manuel López Obrador) and Trump across speeches and formats.

6. Speakers Analysis
   - Identification of the most frequent non-presidential speakers, both overall and by type of event.

7. Topic Modeling (via `topic_modeling.py`)
   - Application of Latent Dirichlet Allocation (LDA) to uncover broader discourse themes.

Scripts
-------
- terms_count.py
  Contains functions for computing term frequencies and generating related plots.

- text_analysis.py
  Core preprocessing and analysis routines, including tokenization and cleaning.

- topic_modeling.py
  Performs topic modeling using LDA to extract latent themes in the speeches.

- analysis.py
  Main driver script that integrates all components, runs the analysis pipeline, and generates outputs.

Figures and Captions
--------------------
- Figure 1: 20 Most Frequent Words  
  Shows the most common words across all speeches, highlighting “pueblo,” “unidos,” and “mujeres” as dominant terms.

- Figure 2: Word Cloud of 100 Most Frequent Words  
  A visual representation of the 100 most frequent words, with size corresponding to frequency.

- Figure 3: Frequent Words by Event Type  
  Compares the 20 most frequent words in morning press conferences versus other addresses.

- Figure 4: Mentions of AMLO and Trump by Event Type  
  Tracks the number of transcripts mentioning each figure across different formats.

- Figure 5: Total Mentions of AMLO and Trump  
  Overall frequency counts of mentions of AMLO and Trump.

- Figure 6: 10 Most Frequent Speakers Overall  
  Identifies cabinet members and officials who most frequently accompany the president in public events.

- Figure 7: Frequent Speakers by Event Type  
  Breaks down the most frequent speakers in morning press conferences versus other addresses.

Purpose
-------
This repository serves both as a case study in computational political analysis and as a replicable framework for studying public communication. 
It is intended for researchers, journalists, and students interested in the intersection of politics, language, and data science.