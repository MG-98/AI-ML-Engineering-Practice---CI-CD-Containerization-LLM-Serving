# MLOps Practice: CI, Containerized Training and LLM Serving

[![Basic ML Code CI](https://github.com/MG-98/AI-ML-Engineering-Practice---CI-CD-Containerization-LLM-Serving/actions/workflows/ci-pipeline.yml/badge.svg)](https://github.com/MG-98/AI-ML-Engineering-Practice---CI-CD-Containerization-LLM-Serving/actions/workflows/ci-pipeline.yml)

Three small, self-contained projects covering the engineering around a model rather than the model itself: automated testing with CI, a reproducible containerized training job, and a containerized REST API serving an open-source LLM.

| Project | What it shows | Verified result |
|---|---|---|
| [CI](#1-ci--github-actions-for-ml-code) | GitHub Actions: lint + test on every change | ✅ Workflow passing |
| [containerized-ml-training](#2-containerized-ml-training--dockerized-training-job) | Parameterized, stateless Docker training job | ✅ Test accuracy **1.00** on Iris |
| [containerized-LLM-Inference-API](#3-containerized-llm-inference-api--serving-an-open-source-llm) | Ollama + Flask/gunicorn `/chat` API in one container | ✅ Serves `smollm2:135m`, input validation |

## Repository structure

```
.
├── .github/workflows/
│   └── ci-pipeline.yml              # GitHub Actions: lint + test on every push to CI/
├── CI/
│   ├── train.py                     # Trains a LogisticRegression classifier on Iris data
│   ├── test_script.py               # pytest sanity test for the training function
│   ├── data.csv                     # Sample dataset
│   └── requirements.txt
├── containerized-ml-training/
│   ├── Dockerfile                   # Containerized, CLI-driven training job
│   ├── src/train.py                 # Training entrypoint (argparse: --input-dir, --output-dir, --C)
│   ├── data/iris.csv
│   ├── output/iris_model.joblib     # Example trained model artifact
│   └── requirements.txt
└── containerized-LLM-Inference-API/
    ├── Dockerfile                   # Container running Ollama + a Flask inference API
    ├── app.py                       # /chat endpoint serving smollm2:135m
    ├── start.sh                     # Boots Ollama, pulls the model, launches gunicorn
    └── requirements.txt
```

## 1. CI — GitHub Actions for ML code

The model (a `LogisticRegression` classifier) is deliberately simple: the point is the pipeline around it.

- `train.py` loads the data, splits train/test and fits the model.
- `test_script.py` is a `pytest` smoke test that fails the build if training raises an exception.
- `.github/workflows/ci-pipeline.yml` runs on every push to `main` that touches `CI/**`: it checks out the repo, sets up Python, installs the dependencies, lints with `flake8` (syntax errors and undefined names fail the build) and runs the tests on a hosted `ubuntu-latest` runner.

**Run the checks locally:**
```bash
cd CI
pip install -r requirements.txt
flake8 . --count --select=E9,F63,F7,F82 --show-source --statistics
pytest
```

## 2. containerized-ml-training — Dockerized training job

A training script packaged as a portable, parameterized container.

- Trains a `LogisticRegression` classifier on the Iris dataset and reports test accuracy.
- Fully CLI-driven (`--input-dir`, `--output-dir`, `--C`), so it can be scheduled or orchestrated without code changes.
- Data and model artifacts go in and out through mounted volumes, so the image itself stays stateless and reusable.

**Build and run:**
```bash
cd containerized-ml-training
docker build -t iris-trainer .
docker run --rm \
  -v "$(pwd)/data:/app/data" \
  -v "$(pwd)/output:/app/output" \
  iris-trainer --input-dir /app/data --output-dir /app/output --C 1.0
```

**Output:**
```
Loading data from: /app/data
Data loaded successfully.
Training Logistic Regression model with C=1.0...
Model accuracy on test set: 1.0000
Model saved to: /app/output/iris_model.joblib
```

## 3. containerized-LLM-Inference-API — Serving an open-source LLM

- Runs [Ollama](https://ollama.com) inside the container to serve a small open-source model (`smollm2:135m`).
- Exposes a Flask + gunicorn REST API with a single `POST /chat` endpoint.
- `start.sh` orchestrates the boot sequence: start the Ollama server, wait until it is ready, pull the model if it is not cached, then launch the API.

**Build and run:**
```bash
cd containerized-LLM-Inference-API
docker build -t llm-inference-api .
docker run --rm -p 5000:5000 llm-inference-api
```

**Call the API:**
```bash
curl -X POST http://localhost:5000/chat \
  -H "Content-Type: application/json" \
  -d '{"prompt": "What is machine learning? Answer in one sentence."}'
```
```json
{"response": "Machine learning is an exciting area of computer science that uses artificial intelligence (AI) and data to create algorithms that enable computers to learn from data without being explicitly programmed."}
```

A request without a prompt is rejected:
```bash
curl -X POST http://localhost:5000/chat -H "Content-Type: application/json" -d '{}'
# {"error": "Missing 'prompt'"}
```

> `smollm2:135m` is chosen to keep the image small and fast on a CPU. It is a 135M-parameter model, so its answers are short and can be inaccurate: swap `MODEL` in `app.py` and `start.sh` for a larger Ollama model when answer quality matters.

## Tech stack

| Area | Tools |
|---|---|
| ML / training | Python, pandas, scikit-learn, joblib |
| LLM serving | Ollama, Flask, gunicorn |
| Containerization | Docker |
| CI/CD | GitHub Actions, flake8, pytest |
