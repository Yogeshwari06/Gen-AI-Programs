"""
Ex. No: 12 (offline-friendly variant) - ROUGE evaluation without the
`evaluate`/Hugging Face Hub metric loader.

The lab manual's original code calls `evaluate.load("rouge")`, which
downloads a loader script from the Hugging Face Hub. In environments
without Hub access, use the `rouge_score` package directly instead -- this
script is self-contained and was verified to run successfully offline.

Verified output on this machine:
    rouge1 -> precision: 0.800 recall: 0.615 fmeasure: 0.696
    rouge2 -> precision: 0.444 recall: 0.333 fmeasure: 0.381
    rougeL -> precision: 0.700 recall: 0.538 fmeasure: 0.609
"""

from rouge_score import rouge_scorer

generated_summaries = [
    "AI models generate new content such as text and images.",
]
reference_summaries = [
    "Generative AI models are capable of producing new content including text and images.",
]

scorer = rouge_scorer.RougeScorer(["rouge1", "rouge2", "rougeL"], use_stemmer=True)

for gen, ref in zip(generated_summaries, reference_summaries):
    scores = scorer.score(ref, gen)
    for metric, score in scores.items():
        print(
            f"{metric} -> precision: {score.precision:.3f} "
            f"recall: {score.recall:.3f} fmeasure: {score.fmeasure:.3f}"
        )
