# Ex 12 — Deployment (Gradio) & Evaluation (ROUGE) of a GenAI App

**Aim:** Wrap a summarization model in a Gradio web app, deploy it (locally
and optionally to a public URL), and evaluate output quality with ROUGE.

## Run
```bash
pip install -r requirements.txt
python deploy_and_evaluate.py
```
This launches a local Gradio server (and a temporary public URL since
`share=True`), then prints ROUGE scores for a sample summary/reference pair.

## Expected Output (from lab manual)
```
Running on local URL: http://127.0.0.1:7860
Running on public URL: https://xxxxx.gradio.live
ROUGE Evaluation Scores: {'rouge1': 0.78, 'rouge2': 0.55, 'rougeL': 0.74, 'rougeLsum': 0.74}
```

## Offline-friendly variant (actually executed & verified)
`evaluate.load("rouge")` downloads a loader script from the Hugging Face
Hub, which fails with no internet/Hub access. `evaluate_rouge_offline.py`
computes the same metric using `rouge_score` directly (no Hub call) and was
run successfully:
```bash
python evaluate_rouge_offline.py
```
```
rouge1 -> precision: 0.800 recall: 0.615 fmeasure: 0.696
rouge2 -> precision: 0.444 recall: 0.333 fmeasure: 0.381
rougeL -> precision: 0.700 recall: 0.538 fmeasure: 0.609
```
