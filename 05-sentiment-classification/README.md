# Ex 5 — Sentiment Analysis & Document Classification

**Aim:** Sentiment classification (SST-2 fine-tuned DistilBERT) and zero-shot
document classification (BART-large-MNLI, NLI-based).

## Run
```bash
pip install -r requirements.txt
python sentiment_classification.py
```

## Expected Output (from lab manual)
```
Review: The new smartphone has an amazing camera and battery life!
 -> POSITIVE (0.999)

Review: The delivery was late and the packaging was damaged.
 -> NEGATIVE (0.998)

Document: The central bank raised interest rates to control rising inflation.
Economy: 0.94
Politics: 0.04
Technology: 0.01
Sports: 0.01
```
