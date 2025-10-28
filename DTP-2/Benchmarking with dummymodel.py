"""
AI Benchmarking Framework (runnable)

How to use:
- This is a single-file benchmarking framework that can evaluate different AI models via an adapter interface.
- By default it runs with a built-in DummyModelAdapter so it "just runs" without API keys.
- To benchmark a real model, implement a ModelAdapter subclass for that model (see OpenAIAdapter skeleton in comments).

What it measures:
- Task correctness (accuracy, precision/recall/F1 for classification)
- Text metrics for generation: BLEU (simple), ROUGE-L (LCS-based)
- Latency (per-call) and throughput (calls/sec)
- Basic resource counts (number of tokens produced estimated by whitespace)

Requirements:
- Pure Python (no external packages required). Works with Python 3.8+

Run:
    python ai_benchmark_framework.py

The script will run sample benchmarks (classification and generation) using the DummyModelAdapter and print/save results to ./results.json

"""

from __future__ import annotations
import time
import json
import math
import statistics
from typing import List, Dict, Any, Tuple, Optional
import random
import csv
import os

# ---------------------------
# Model Adapter interface
# ---------------------------
class ModelAdapter:
    """Adapter interface any model must implement to be benchmarked."""
    def name(self) -> str:
        raise NotImplementedError

    def classify(self, inputs: List[str]) -> List[str]:
        """Classify each input and return a label per input."""
        raise NotImplementedError

    def generate(self, prompts: List[str], max_len: int = 128) -> List[str]:
        """Generate a piece of text for each prompt."""
        raise NotImplementedError

# ---------------------------
# Dummy adapter (always runs)
# ---------------------------
class DummyModelAdapter(ModelAdapter):
    """A simple deterministic adapter used for running the framework without any dependencies.
    - classify: returns 'positive' if input contains 'good' or 'nice', else 'negative'
    - generate: echoes the prompt and appends a short sentence
    """
    def __init__(self):
        self._name = "DummyModel-v1"

    def name(self) -> str:
        return self._name

    def classify(self, inputs: List[str]) -> List[str]:
        out = []
        for s in inputs:
            s_low = s.lower()
            if any(k in s_low for k in ['good','nice','great','love','excellent','positive']):
                out.append('positive')
            else:
                out.append('negative')
        return out

    def generate(self, prompts: List[str], max_len: int = 128) -> List[str]:
        out = []
        for p in prompts:
            # simple generation: repeat prompt and add a short summary-like sentence
            addition = ' This is a short generated continuation.'
            text = (p.strip() + '\n')[:max_len]
            # If prompt is short, append addition
            if len(text) < max_len:
                text += addition
            out.append(text[:max_len])
        return out

# ---------------------------
# Example: how to implement an OpenAI adapter (skeleton, not active)
# ---------------------------
# class OpenAIAdapter(ModelAdapter):
#     def __init__(self, api_key: str):
#         import openai
#         openai.api_key = api_key
#         self.client = openai
#     def name(self):
#         return 'OpenAI-GPT'
#     def classify(self, inputs):
#         # Make batch or per-call requests to OpenAI classification/generation endpoints and map to labels
#         pass
#     def generate(self, prompts, max_len=128):
#         # Use client.Completion.create or ChatCompletion
#         pass

# ---------------------------
# Metrics
# ---------------------------

def accuracy(preds: List[str], refs: List[str]) -> float:
    assert len(preds) == len(refs)
    if len(preds) == 0:
        return 0.0
    correct = sum(1 for p, r in zip(preds, refs) if p == r)
    return correct / len(preds)


def precision_recall_f1(preds: List[str], refs: List[str], positive_label: str) -> Tuple[float,float,float]:
    tp = fp = fn = 0
    for p, r in zip(preds, refs):
        if p == positive_label and r == positive_label:
            tp += 1
        elif p == positive_label and r != positive_label:
            fp += 1
        elif p != positive_label and r == positive_label:
            fn += 1
    prec = tp / (tp + fp) if (tp + fp) > 0 else 0.0
    rec = tp / (tp + fn) if (tp + fn) > 0 else 0.0
    f1 = 2 * prec * rec / (prec + rec) if (prec + rec) > 0 else 0.0
    return prec, rec, f1

# Simple BLEU (corpus-level, up to 4-grams), no smoothing
# BLEU (Bilingual Evaluation Understudy) is a widely-used automated metric for evaluating the quality of 
# machine-translated (or more generally machine-generated) text by comparing it against one or more human reference translations.
def simple_bleu(references: List[str], hypotheses: List[str], max_n=4) -> float:
    def ngram_counts(s: str, n: int) -> Dict[Tuple[str,...], int]:
        toks = s.split()
        counts = {}
        for i in range(len(toks)-n+1):
            ng = tuple(toks[i:i+n])
            counts[ng] = counts.get(ng, 0) + 1
        return counts

    precisions = []
    for n in range(1, max_n+1):
        match = 0
        total = 0
        for ref, hyp in zip(references, hypotheses):
            ref_counts = ngram_counts(ref, n)
            hyp_counts = ngram_counts(hyp, n)
            total += sum(hyp_counts.values())
            for ng, cnt in hyp_counts.items():
                match += min(cnt, ref_counts.get(ng, 0))
        p_n = (match / total) if total > 0 else 0.0
        precisions.append(p_n)
    # Geometric mean of precisions
    if any(p == 0 for p in precisions):
        geo_mean = 0.0
    else:
        geo_mean = math.exp(sum(math.log(p) for p in precisions) / len(precisions))
    # Brevity penalty
    # The brevity penalty (BP) is a component of the BLEU score metric (used in machine‐translation / text generation evaluation
    ref_len = sum(len(r.split()) for r in references)
    hyp_len = sum(len(h.split()) for h in hypotheses)
    bp = 1.0 if hyp_len > ref_len else math.exp(1 - ref_len / hyp_len) if hyp_len > 0 else 0.0
    return bp * geo_mean

# ROUGE-L based on longest common subsequence (sentence-level averaged)
def rouge_l(references: List[str], hypotheses: List[str]) -> float:
    def lcs(a: List[str], b: List[str]) -> int:
        # dynamic programming LCS length
        n, m = len(a), len(b)
        dp = [[0] * (m+1) for _ in range(n+1)]
        for i in range(n-1, -1, -1):
            for j in range(m-1, -1, -1):
                if a[i] == b[j]:
                    dp[i][j] = 1 + dp[i+1][j+1]
                else:
                    dp[i][j] = max(dp[i+1][j], dp[i][j+1])
        return dp[0][0]

    scores = []
    for ref, hyp in zip(references, hypotheses):
        r_tokens = ref.split()
        h_tokens = hyp.split()
        if len(r_tokens) == 0 or len(h_tokens) == 0:
            scores.append(0.0)
            continue
        l = lcs(r_tokens, h_tokens)
        prec = l / len(h_tokens)
        rec = l / len(r_tokens)
        if prec + rec == 0:
            f = 0.0
        else:
            f = (2 * prec * rec) / (prec + rec)
        scores.append(f)
    return sum(scores) / len(scores) if scores else 0.0

# ---------------------------
# Benchmark runner
# ---------------------------
class BenchmarkResult:
    def __init__(self, model_name: str, task: str, metrics: Dict[str, Any], details: Optional[Dict[str,Any]] = None):
        self.model_name = model_name
        self.task = task
        self.metrics = metrics
        self.details = details or {}

    def to_dict(self) -> Dict[str, Any]:
        return {
            'model': self.model_name,
            'task': self.task,
            'metrics': self.metrics,
            'details': self.details,
        }


class BenchmarkRunner:
    def __init__(self, model: ModelAdapter):
        self.model = model

    def _time_calls(self, fn, inputs: List[str], batch_size: int = 1) -> Tuple[List[Any], Dict[str, Any]]:
        """Run fn over inputs measuring latency and throughput. fn should accept a list of inputs and return list of outputs."""
        latencies = []
        outputs = []
        start_wall = time.perf_counter()
        # naive batching
        for i in range(0, len(inputs), batch_size):
            batch = inputs[i:i+batch_size]
            t0 = time.perf_counter()
            out = fn(batch)
            t1 = time.perf_counter()
            batch_latency = (t1 - t0) / max(1, len(batch))
            latencies.append(batch_latency)
            outputs.extend(out)
        total_time = time.perf_counter() - start_wall
        throughput = len(inputs) / total_time if total_time > 0 else 0.0
        stats = {
            'calls': len(inputs),
            'total_time_s': total_time,
            'throughput_calls_per_s': throughput,
            'latency_mean_s': statistics.mean(latencies) if latencies else 0.0,
            'latency_p50_s': statistics.median(latencies) if latencies else 0.0,
            'latency_p95_s': sorted(latencies)[int(0.95 * len(latencies))-1] if latencies else 0.0,
        }
        return outputs, stats

    def benchmark_classification(self, inputs: List[str], labels: List[str], positive_label: str = 'positive') -> BenchmarkResult:
        preds, runtime = self._time_calls(self.model.classify, inputs)
        acc = accuracy(preds, labels)
        prec, rec, f1 = precision_recall_f1(preds, labels, positive_label)
        metrics = {
            'accuracy': acc,
            'precision': prec,
            'recall': rec,
            'f1': f1,
        }
        metrics.update(runtime)
        details = {'predictions': preds, 'references': labels}
        return BenchmarkResult(self.model.name(), 'classification', metrics, details)

    def benchmark_generation(self, prompts: List[str], references: List[str]) -> BenchmarkResult:
        hyps, runtime = self._time_calls(lambda ps: self.model.generate(ps, max_len=256), prompts, batch_size=1)
        # estimate tokens as whitespace-separated tokens
        token_counts = [len(h.split()) for h in hyps]
        avg_tokens = sum(token_counts) / len(token_counts) if token_counts else 0
        bleu = simple_bleu(references, hyps)
        rouge = rouge_l(references, hyps)
        metrics = {
            'avg_output_tokens': avg_tokens,
            'bleu': bleu,
            'rouge_l': rouge,
        }
        metrics.update(runtime)
        details = {'generations': hyps, 'references': references}
        return BenchmarkResult(self.model.name(), 'generation', metrics, details)

# ---------------------------
# Sample datasets
# ---------------------------
SAMPLE_CLASSIFICATION = [
    ("I love this product, it is excellent.", 'positive'),
    ("This is the worst experience I've had.", 'negative'),
    ("Quite good, I'm satisfied.", 'positive'),
    ("Not what I expected, pretty bad.", 'negative'),
    ("A nice touch and great service.", 'positive'),
]

SAMPLE_GENERATION = [
    ("Write a short summary of climate change in one sentence.", "Climate change refers to long-term shifts in temperatures and weather patterns, mainly due to human activities like burning fossil fuels."),
    ("Summarize the benefits of exercise.", "Regular exercise improves physical health, boosts mental well-being, and reduces risk of chronic diseases."),
    ("Give a short intro to photosynthesis.", "Photosynthesis is the process by which green plants use sunlight to convert carbon dioxide and water into glucose and oxygen."),
]

# ---------------------------
# Utility: save results
# ---------------------------
def save_results(results: List[BenchmarkResult], path_json: str = 'results.json', path_csv: str = 'results.csv'):
    os.makedirs(os.path.dirname(path_json) or '.', exist_ok=True)
    serial = [r.to_dict() for r in results]
    with open(path_json, 'w', encoding='utf-8') as f:
        json.dump(serial, f, indent=2)
    # Also create a flattened CSV summmary
    headers = ['model', 'task'] + sorted({k for r in serial for k in r['metrics'].keys()})
    with open(path_csv, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(headers)
        for r in serial:
            row = [r['model'], r['task']]
            for h in headers[2:]:
                row.append(r['metrics'].get(h, ''))
            writer.writerow(row)
    print(f"Saved JSON -> {path_json}")
    print(f"Saved CSV  -> {path_csv}")

# ---------------------------
# Main: run sample benchmarks
# ---------------------------
def main():
    print("AI Benchmarking Framework - running sample benchmarks with DummyModelAdapter")
    model = DummyModelAdapter()
    runner = BenchmarkRunner(model)

    # Classification
    texts = [t for t, _ in SAMPLE_CLASSIFICATION]
    labs = [l for _, l in SAMPLE_CLASSIFICATION]
    class_result = runner.benchmark_classification(texts, labs, positive_label='positive')
    print('\nClassification metrics:')
    print(json.dumps(class_result.metrics, indent=2))

    # Generation
    prompts = [p for p, _ in SAMPLE_GENERATION]
    refs = [r for _, r in SAMPLE_GENERATION]
    gen_result = runner.benchmark_generation(prompts, refs)
    print('\nGeneration metrics:')
    print(json.dumps(gen_result.metrics, indent=2))

    # Save results
    save_results([class_result, gen_result], path_json='results.json', path_csv='results.csv')

if __name__ == '__main__':
    main()
