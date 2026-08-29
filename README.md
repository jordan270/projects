# F1 Race Sentiment Tracker

Uses a pre-trained HuggingFace sentiment-analysis model to gauge fan reactions to F1 races from text comments.

## Setup
uv sync
uv run project.py

## Known limitation
The model struggles with sarcasm and mixed-sentiment comments (e.g., "oh great, another red flag" reads as positive due to the word "great").