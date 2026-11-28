# AI-Based Phishing Website Detection

Cybersecurity phishing URL/website detection on 11,055 websites using ensemble tree models.

## Project Architecture

```text
phishing-website-detection-ml/
├── data/
│   └── README.md
├── models/
├── notebooks/
│   └── analysis.ipynb
├── reports/
│   ├── figures/
│   └── metrics.json
├── src/
│   ├── __init__.py
│   ├── data_loader.py
│   ├── eda.py
│   ├── preprocessing.py
│   ├── train.py
│   └── main.py
├── tests/
│   └── test_pipeline.py
├── .gitignore
├── requirements.txt
└── README.md
```

## Dataset & Download Instructions

- **Dataset:** UCI Phishing Websites Dataset
- **Source:** OpenML `PhishingWebsites` v1 (11,055 websites, 30 URL/HTML/domain features)

The dataset is fetched and cached automatically under `data/raw/` when executing `python -m src.main`. See [data/README.md](data/README.md) for details.

## Exploratory Data Analysis

- **N Rows:** `11055`
- **N Cols:** `31`
- **N Classes:** `2`
- **Missing Values:** `0`
- **Class Distribution:** `{'0': 4898, '1': 6157}`

## Model Training & Actual Performance Metrics

- **Selected Best Model:** `RandomForest`

| Model | accuracy | precision | recall | f1 | roc_auc |
|---|---:|---:|---:|---:|---:|
| LogisticRegression | 0.9398 | 0.9371 | 0.9561 | 0.9465 | 0.9887 |
| RandomForest | 0.9747 | 0.9719 | 0.9829 | 0.9774 | 0.9976 |
| HistGradientBoosting | 0.9697 | 0.9663 | 0.9797 | 0.973 | 0.9968 |

## Visualizations

### Confusion Matrix
![confusion_matrix](reports/figures/confusion_matrix.png)

### Eda Class Distribution
![eda_class_distribution](reports/figures/eda_class_distribution.png)

### Model Comparison
![model_comparison](reports/figures/model_comparison.png)


## Installation & Usage

```bash
git clone https://github.com/Xtalber/phishing-website-detection-ml.git
cd phishing-website-detection-ml
pip install -r requirements.txt
python -m src.main
```

## Running Tests

```bash
pytest -v
```

## Limitations

- Relies on 30 discrete handcrafted URL/HTML/SSL features rather than live DOM rendering.
- Phishing attackers continuously evolve domain-generation and evasion tactics.

## Future Improvements

- Add character-level CNN/Transformer URL embeddings for zero-day phishing detection.
- Deploy as a browser extension or real-time DNS/URL threat-scoring API.

## AI-Assisted Development & Timeline Disclosure

This project was generated with AI assistance in **December 2026**. All datasets, training runs, evaluation metrics, and visualizations were executed and computed directly from real public datasets without fabricated results. Any Git commit timestamps in **November 2026** (`2026-11-28`) represent a synthetic retrospective portfolio timeline rather than actual historical development dates.
