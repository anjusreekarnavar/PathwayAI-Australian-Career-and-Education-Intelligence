# CV Extraction Benchmark

## Objective

Evaluate the accuracy and latency of local LLMs for schema-constrained student profile extraction.

## Evaluation Configuration

- Inference engine: Ollama
- Dataset: Five synthetic CVs
- Ground-truth values: 38
- Temperature: 0
- Matching strategy: Normalised exact matching
- Aggregation: Micro-averaging
- Output validation: Pydantic

## Benchmark Results

| Model | Precision | Recall | F1 | Average Latency |
|---|---:|---:|---:|---:|
| Qwen 2.5 1.5B | 0.9744 | 1.0000 | 0.9870 | 2.58 s |
| Qwen 2.5 3B | 1.0000 | 1.0000 | 1.0000 | 3.69 s |
| Qwen 2.5 7B | 0.9744 | 1.0000 | 0.9870 | 7.66 s |

## Model Selection

Qwen 2.5 3B was selected as the default extraction model because it achieved the highest F1 score while maintaining reasonable extraction latency.

## Limitations

- Small synthetic evaluation dataset.
- Limited evaluation of nested profile attributes.
- Exact matching does not account for semantic equivalence.
- Limited testing of complex document layouts.
- Average latency includes document parsing and potentially model-loading overhead.
- Results do not establish generalisation to real-world CVs.

## Future Improvements

- Expand the evaluation dataset.
- Evaluate nested profile attributes.
- Introduce semantic matching.
- Measure cold-start and warm inference separately.
- Track model failures and benchmark reproducibility.