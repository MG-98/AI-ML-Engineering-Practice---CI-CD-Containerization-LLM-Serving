# Huawei AI/ML Engineer — Interview Preparation

Hands-on projects built to prepare for the **AI/ML Engineer (Leased Labor, 18-months)** technical screen at Huawei's Heisenberg Research Center (Automotive Engineering Lab / Safety Team), Munich.

The role focuses on building and operating AI/ML pipelines rather than pure research — so this repo demonstrates practical MLOps skills called out in the job description: end-to-end pipeline setup, training automation, containerization, CI/CD, and deploying open-source models for benchmarking.

## Repository structure

```
.
├── .github/workflows/
│   └── ci-pipeline.yml              # GitHub Actions: lint + test on every push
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

## Projects

### 1. CI — GitHub Actions for ML Code
A small, focused project built specifically to get hands-on with **GitHub Actions**, mapped to the job's "CI/CD environments... build/deploy process automation" requirement. The ML code itself (a `LogisticRegression` classifier) is intentionally simple — the point of this project is the pipeline around it, not the model.

- `train.py` loads data, splits train/test, and fits the model.
- `test_script.py` is a `pytest` smoke test that fails the build if training raises an exception.
- `.github/workflows/ci-pipeline.yml` defines the actual GitHub Actions workflow: it triggers on every push to `main` that touches `CI/**`, checks out the repo, sets up Python 3.9, installs dependencies, lints with `flake8`, and runs the test suite — all in a hosted `ubuntu-latest` runner.

This demonstrates the core GitHub Actions concepts: triggers (`on: push`, path filters), jobs and steps, using marketplace actions (`actions/checkout`, `actions/setup-python`), and gating a build on lint + test results.


### 2. containerized-ml-training — Dockerized Training Job
Demonstrates packaging a training script as a portable, parameterized container — directly relevant to "set up and maintain end-to-end AI pipelines" and "automate the AI engineering lifecycle."

- Trains a `LogisticRegression` classifier on the Iris dataset.
- Fully CLI-driven (`--input-dir`, `--output-dir`, `--C`) so it can be scheduled or orchestrated without code changes.
- Data and model artifacts are passed in/out via mounted volumes, keeping the image itself stateless and reusable.

**Build & run:**
```bash
cd containerized-ml-training
docker build -t iris-trainer .
docker run --rm \
  -v "$(pwd)/data:/app/data" \
  -v "$(pwd)/output:/app/output" \
  iris-trainer --input-dir /app/data --output-dir /app/output --C 1.0
```

### 3. containerized-LLM-Inference-API — Serving an Open-Source LLM
Directly maps to "deploy open-source models and conduct benchmarks" and "experience in deploying AI models using LLM related model."

- Runs [Ollama](https://ollama.com) inside the container to serve a small open-source model (`smollm2:135m`).
- Exposes a Flask + gunicorn REST API with a single `POST /chat` endpoint.
- `start.sh` orchestrates the full boot sequence: start the Ollama server, wait until it's ready, pull the model if not cached, then launch the API.

**Build & run:**
```bash
cd containerized-LLM-Inference-API
docker build -t llm-inference-api .
docker run --rm -p 5000:5000 llm-inference-api
```

**Call the API:**
```bash
curl -X POST http://localhost:5000/chat \
  -H "Content-Type: application/json" \
  -d '{"prompt": "Explain what a Docker ENTRYPOINT does."}'
```

## Tech stack

| Area | Tools |
|---|---|
| ML / training | Python, pandas, scikit-learn, joblib |
| LLM serving | Ollama, Flask, gunicorn |
| Containerization | Docker |
| CI/CD | GitHub Actions, flake8, pytest |
