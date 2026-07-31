# Ex 1 — Text Generation Using Pre-Trained Foundation Models

**Aim:** Generate coherent text from a prompt using GPT-2 and explore decoding
strategies (greedy, sampling, top-k / top-p).

## Run
```bash
pip install -r requirements.txt
python text_generation.py
```

## Expected Output (from lab manual)
```
--- Generated Text 1 ---
Artificial Intelligence will transform the future of healthcare, education,
and transportation by enabling smarter decision making and automating
repetitive tasks across industries.

--- Generated Text 2 ---
Artificial Intelligence will transform the future of work by creating new
job roles while automating routine processes in manufacturing and services.
```
> Note: exact wording will vary slightly run-to-run even with `set_seed(42)`
> depending on your installed `transformers`/`torch` version.
