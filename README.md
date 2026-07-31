# CS4V48 — GenAI & LLM Lab Manual

12 experiments from the *GenAI and LLM Laboratory* (CS4V48) manual, each in
its own folder with runnable code, a `requirements.txt`, and a `README.md`
containing the aim, run instructions, and expected output.

| # | Experiment | Key Model(s) |
|---|---|---|
| 1 | [Text Generation](./01-text-generation) | GPT-2 |
| 2 | [Prompt Engineering](./02-prompt-engineering) | GPT-2 |
| 3 | [Conversational Chatbot](./03-conversational-chatbot) | DialoGPT-medium |
| 4 | [Summarization & QA](./04-summarization-qa) | BART-large-CNN, DistilBERT-SQuAD |
| 5 | [Sentiment & Zero-Shot Classification](./05-sentiment-classification) | DistilBERT-SST2, BART-large-MNLI |
| 6 | [RAG with Vector DB](./06-rag-vector-db) | Sentence-Transformers, FAISS, FLAN-T5 |
| 7 | [Code Generation & Debugging](./07-code-generation) | CodeGen-350M-mono |
| 8 | [Image Generation (Diffusion)](./08-image-generation-diffusion) | Stable Diffusion v1.5 |
| 9 | [Multimodal (Captioning + VQA)](./09-multimodal-blip) | BLIP |
| 10 | [Fine-Tuning](./10-fine-tuning) | DistilBERT on IMDB |
| 11 | [Multimedia Content Generation](./11-multimedia-content-gen) | FLAN-T5, Stable Diffusion, gTTS |
| 12 | [Deployment & Evaluation](./12-deployment-gradio-eval) | BART-large-CNN + Gradio + ROUGE |

## ⚠️ Execution status — please read

This repo was assembled and syntax-verified (`python -m py_compile`) in an
environment **without access to the Hugging Face Hub or a GPU**. That means:

- Every script that loads a pretrained checkpoint (all except the
  offline ROUGE variant in Ex 12) could **not** be executed end-to-end here,
  because `huggingface.co` isn't reachable from that sandbox.
- The "Expected Output" blocks in each README are **taken directly from the
  lab manual**, not captured from a real run in this repo — treat them as a
  reference for what correct output should look like, not as verified logs.
- The one piece that *was* actually run and verified is
  [`12-deployment-gradio-eval/evaluate_rouge_offline.py`](./12-deployment-gradio-eval/evaluate_rouge_offline.py),
  which computes ROUGE without needing the Hub.

**To get real outputs:** run these on a machine/notebook with internet
access (Google Colab is what the manual assumes — free GPU for Ex 8/10/11).
Recommended order:
```bash
pip install -r <experiment-folder>/requirements.txt
python <experiment-folder>/<script>.py
```
Paste your actual console output into each folder's `README.md` (replacing
the "from lab manual" note) once you've run it, so your submission reflects
real results rather than the manual's sample text.

## Repo layout
```
genai-llm-lab/
├── 01-text-generation/
│   ├── text_generation.py
│   ├── requirements.txt
│   └── README.md
├── 02-prompt-engineering/
...
└── 12-deployment-gradio-eval/
    ├── deploy_and_evaluate.py
    ├── evaluate_rouge_offline.py   # actually runs without Hub access
    ├── requirements.txt
    └── README.md
```

## Notes on a few experiments
- **Ex 3 (Chatbot):** the manual's script uses `input()` in a loop, so it's
  interactive only. `chatbot_scripted.py` is a non-interactive variant with
  fixed turns, useful for automated testing/grading.
- **Ex 8, 10, 11:** need a GPU. Use Colab's free GPU runtime (`Runtime →
  Change runtime type → GPU`).
- **Ex 12:** the manual's code calls `evaluate.load("rouge")`, which itself
  needs Hub access to fetch a metric script — `evaluate_rouge_offline.py`
  avoids that dependency and was verified to run.
