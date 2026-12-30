# Job Advertisement Extraction Benchmark

## Objective

Evaluate the accuracy and inference latency of locally hosted LLMs for structured Australian job advertisement extraction.

## Experimental Configuration

- Inference engine: Ollama
- Structured output: Pydantic JSON schema
- Temperature: 0
- Dataset: Five synthetic Australian IT job advertisements
- Total skill requirements: 33
- Evaluation: Normalised exact matching and micro-averaged precision, recall and F1
- Execution environment: Apple Silicon Mac
- Models: Qwen 2.5 1.5B, 3B and 7B

## Results

| Model | Overall F1 | Skill F1 | Requirement F1 | Salary F1 | Average latency |
|---|---:|---:|---:|---:|---:|
| qwen2.5:1.5b | 0.6589 | 0.9851 | 0.1194 | 0.8462 | 3.77s |
| qwen2.5:3b | 0.8527 | 0.9688 | 0.9688 | 0.8462 | 6.41s |
| qwen2.5:7b | 0.6875 | 0.7308 | 0.7308 | 0.6364 | 7.71s |

## Findings

- The 3B model achieved the highest overall extraction F1.
- The 1.5B model achieved excellent skill name extraction but substantially lower skill-requirement F1.
- The 7B model performed worse than the 3B model in both overall F1 and average inference latency.
- Model parameter count alone was not a reliable predictor of task-specific performance.

## Model Selection

Retain qwen2.5:3b as the default job advertisement extraction model.

The model provides the strongest observed balance between structured extraction accuracy, requirement classification and local inference latency.

## Limitations

- Small synthetic evaluation dataset.
- Exact matching penalises semantically equivalent paraphrasing.
- Composite record evaluation does not provide complete attribute-level error analysis.
- Skill names and skill-requirement pairs both contribute to overall F1.
- Correctly absent optional fields are not explicitly rewarded as true negatives.
- Source evidence accuracy is not independently evaluated.
- Model loading and inference latency are not measured separately.
- Results do not establish generalisation to real-world advertisements.

## Future Improvements

- Expand the evaluation dataset using permitted real-world advertisements.
- Introduce semantic and attribute-level evaluation.
- Evaluate source evidence and unsupported information.
- Benchmark cold-start and warm inference separately.
- Introduce confidence-aware extraction and human review for critical requirements.
- Evaluate duplicate detection using labelled advertisement pairs.