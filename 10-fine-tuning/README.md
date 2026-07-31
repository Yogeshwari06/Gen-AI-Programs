# Ex 10 — Fine-Tuning DistilBERT for Domain-Specific Classification

**Aim:** Fine-tune `distilbert-base-uncased` on a 2,000-sample subset of
IMDB reviews for binary sentiment classification (transfer learning).

## Run
> GPU recommended (Google Colab).
```bash
pip install -r requirements.txt
python fine_tune_distilbert.py
```

## Expected Output (from lab manual)
```
Epoch 1/2 - loss: 0.41 - accuracy: 0.83
Epoch 2/2 - loss: 0.24 - accuracy: 0.89
Evaluation metrics: {'eval_loss': 0.28, 'eval_accuracy': 0.887}
```
