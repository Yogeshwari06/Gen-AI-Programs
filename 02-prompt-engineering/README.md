# Ex 2 — Prompt Engineering Techniques

**Aim:** Implement zero-shot, few-shot, and chain-of-thought prompting and
compare their effect on output quality.

## Run
```bash
pip install -r requirements.txt
python prompt_engineering.py
```

## Expected Output (from lab manual)
```
=== Zero-shot ===
Sentiment: Positive

=== Few-shot ===
Review: 'The product quality is excellent!'
Sentiment: Positive

=== Chain-of-Thought ===
A: Let's think step by step. 120 - 45 = 75. 75 + 30 = 105. The answer is 105.
```
> Note: base `gpt2` is not instruction-tuned, so real runs are often less
> clean than the manual's sample output. For more reliable results, swap in
> an instruction-tuned model (e.g. `google/flan-t5-base`) or an OpenAI/Gemini API call.
