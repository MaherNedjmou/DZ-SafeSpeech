# DZ-SafeSpeech

**An AI-powered hate speech detection system for Modern Standard Arabic, Algerian Arabic, and Arabizi.**

DZ-SafeSpeech explores the use of transformer-based language models to detect hateful content in Arabic text, with particular attention to the linguistic characteristics of Algerian dialect and informal Arabizi writing. The project combines a data collection and preparation pipeline, DziriBERT fine-tuning, semi-supervised data labelling, and a web application built with React and FastAPI.

---

## Table of contents

- [Overview](#overview)
- [Objectives](#objectives)
- [Project pipeline](#project-pipeline)
- [Data collection](#1-data-collection)
- [Preprocessing](#2-preprocessing)
- [Model training and comparison](#3-model-training-and-comparison)
- [Semi-supervised labelling and final fine-tuning](#4-semi-supervised-labelling-and-final-fine-tuning)
- [Evaluation](#evaluation)
- [Web application](#web-application)
- [Repository structure](#repository-structure)
- [Models and datasets](#models-and-datasets)
- [Running the notebooks](#running-the-notebooks)
- [Technology stack](#technology-stack)
- [Presentation](#presentation)

## Overview

Hate speech detection in Arabic is challenging because of linguistic variation, dialect diversity, informal spelling, and the limited availability of high-quality labelled data. These challenges are especially significant for Algerian Arabic and Arabizi.

DZ-SafeSpeech aims to address this problem with a binary text-classification system that distinguishes between:

- **Hate speech**
- **Non-hate speech**

The project covers Modern Standard Arabic, Algerian Arabic (Darija), and Arabizi (Arabic written using Latin characters and numerals). The collected data also includes some examples from neighbouring Maghrebi dialects.

## Objectives

- Build a dataset that better represents Algerian Arabic, Arabic, and Arabizi.
- Combine and prepare data from multiple annotated sources.
- Fine-tune DziriBERT models for hate speech classification.
- Use semi-supervised learning and soft voting to label additional collected comments.
- Integrate the selected model into a web application.
- Provide additional context about detected hateful content through a generative AI service.

## Project pipeline

The work was organized into five main phases:

1. Data collection
2. Data preprocessing
3. Model training and comparison
4. Semi-supervised labelling and final fine-tuning
5. Frontend and backend development

The overall training workflow is illustrated below:

```mermaid
flowchart TD
    A[Annotated datasets and collected comments] --> B[Data cleaning and preprocessing]
    B --> C[Initial labelled training data]
    C --> D1[Model 1: DziriBERT full fine-tuning]
    C --> D2[Model 2: DziriBERT LoRA fine-tuning]
    C --> D3[Model 3: DziriBERT full fine-tuning]
    E[Facebook comments collected with Apify] --> F[Preprocessing and filtering]
    F --> G[Unlabelled comments]
    D1 --> H[Soft-voting predictions]
    D2 --> H
    D3 --> H
    G --> I[Semi-supervised labelling]
    H --> I
    I --> J[New labelled training examples]
    J --> K[Select best model and final LoRA fine-tuning]
    K --> L[Hate speech detection model]
    L --> M[FastAPI backend]
    M --> N[React frontend]
    M --> O[Gemini API for category and explanation]
```

## 1. Data collection

Several existing datasets were combined to build a broader collection of hateful and non-hateful Arabic text. The sources explored in the project included:

- AlgD Toxicity Speech Dataset
- Arabizi Offensive Language Dataset
- T-HSAB
- NArabizi Set
- Arabic Hate Speech Dataset
- AJCommentsClassification
- GPT-generated examples
- Web-scraped comments from Facebook and YouTube

The initial merged data contained approximately **18,000 annotated comments** from multiple sources. It included Algerian Arabic, with some Tunisian and Moroccan dialect examples, but had limited representation of Modern Standard Arabic and Arabizi. Additional data and generated examples were therefore used to improve coverage.

### Web scraping

Facebook and YouTube comments were collected using the **Apify API**. The presentation describes a collection of approximately **70,000 Facebook comments**, which were subsequently preprocessed and filtered to create a larger pool of unlabelled examples.

The goal was to improve the diversity of topics and hate-speech categories represented in the data.

## 2. Preprocessing

The preprocessing stage focused on reducing noise while preserving the meaning of Arabic and dialectal text. The steps documented in the project included:

- Removing user mentions (for example, `@username`).
- Removing URLs.
- Trimming unnecessary leading and trailing whitespace.
- Converting text to lowercase where applicable.
- Normalizing Arabic letter variants, including forms of Alef (أ، إ، آ، ا).

The resulting text was prepared for model training and subsequent inference.

## 3. Model training and comparison

Multiple DziriBERT training configurations were explored and compared.

| Model | Training approach | Accuracy | F1-score | Precision | Recall |
|---|---|---:|---:|---:|---:|
| DziriBERT-83 | Full fine-tuning | 83.00% | 83.31% | 83.30% | 83.30% |
| DziriBERT-84 | LoRA fine-tuning | 84.25% | 84.44% | 83.41% | 85.50% |
| DziriBERT-87 | Full fine-tuning | 87.44% | 87.43% | 87.50% | 87.60% |

These are the model-comparison results reported in the project presentation. The experiments helped identify a stronger candidate for the subsequent semi-supervised and final fine-tuning stage.

## 4. Semi-supervised labelling and final fine-tuning

To expand the labelled dataset, the project used a semi-supervised approach:

1. Collect additional Facebook comments using Apify.
2. Preprocess and filter the collected comments.
3. Use the trained candidate models to predict labels for unlabelled examples.
4. Apply **soft voting**, combining model prediction scores using a weighted average.
5. Retain reliable predictions to create additional labelled training examples.
6. Select the best-performing candidate and perform final fine-tuning using LoRA.

The presentation reports that approximately **30,000 additional examples** were generated through this labelling process.

This stage was intended to increase the amount and diversity of training data without relying exclusively on manual annotation.

## Evaluation

The project presentation reports the following results for the final evaluation:

- Approximately **93% accuracy**.
- Precision and recall of approximately **92%**, described as balanced in the presentation.

The confusion matrix shown in the presentation contains the following counts:

| Actual class | Predicted normal | Predicted hate speech |
|---|---:|---:|
| Normal | 2,105 | 157 |
| Hate speech | 199 | 2,062 |

These results indicate that the classifier distinguishes between the two classes while still making some false-positive and false-negative predictions. Evaluation figures should be interpreted in the context of the test split and dataset used.

## Web application

The trained classification model is integrated into a web application with a React frontend and a FastAPI backend.

### Frontend

The user interface was developed using **React.js and Material UI (MUI)**. It allows users to:

- Enter text for analysis.
- View the binary prediction: normal or hate speech.
- View additional information when hate speech is detected, including its category and a human-readable description.

The frontend communicates with the backend through API requests.

### Backend

The backend is implemented with **FastAPI** and is responsible for:

- Loading and running the DziriBERT classification model.
- Returning the hate / non-hate prediction.
- Calling the Gemini API when hate speech is detected.
- Obtaining an additional category and a short contextual description from Gemini.

The classification model performs the detection; Gemini is used for the supplementary explanation rather than replacing the classifier.

### Deployment

The presentation describes hosting the frontend on **Vercel** and the backend on **Render**.

## Repository structure

```text
DZ-SafeSpeech/
│
├── Backend_Frontend/
│   ├── frontend_wanlp/       # React + MUI frontend
│   └── hate_speech_api/      # FastAPI backend
│
├── model/
│   ├── dziri_binary_final.ipynb
│   ├── lora_dziri_final.ipynb
│   └── ...                   # Datasets and model-related files
│
├── presentation/
│   └── ...                   # Project presentation (PDF)
│
└── README.md
```

## Models and datasets

The repository's `model/` directory contains the training notebooks and model-related data.

The two main notebooks are:

- `dziri_binary_final.ipynb` — base-model training workflow.
- `lora_dziri_final.ipynb` — LoRA fine-tuning workflow.

The training workflow uses the following dataset files or dataset groups:

| Dataset | Role in the workflow |
|---|---|
| `hate_final.csv` | Hate-speech examples for base training |
| `normal_final.csv` | Non-hate-speech examples for base training |
| `nohate_balance` | Non-hate examples used in the later training workflow |
| `hate_balance` | Hate-speech examples used in the later training workflow |
| `balanced_soft_vote` | Balanced data produced/used in the soft-voting workflow |

The project presentation also documents the upstream collection sources and the semi-supervised creation of additional labelled examples. Refer to the notebooks for the exact preprocessing, training configuration, and saved model paths.

## Running the notebooks

The notebooks can be opened with Jupyter Notebook or JupyterLab.

1. Clone the repository:

   ```bash
   git clone https://github.com/MaherNedjmou/DZ-SafeSpeech.git
   cd DZ-SafeSpeech
   ```

2. Set up a Python environment with the dependencies required by the notebooks, including the relevant PyTorch and Hugging Face libraries.

3. Open the `model/` directory in Jupyter.

4. Run `dziri_binary_final.ipynb` to execute the base-model workflow.

5. Run `lora_dziri_final.ipynb` for the LoRA fine-tuning workflow.

**Important:** The LoRA workflow depends on the corresponding base model being available. Check the model and dataset paths configured inside the notebooks before running them. Exact hardware requirements depend on the selected model configuration and training settings.

## Downloading the trained models

Pre-trained model files are also available through Google Drive:

- **Base model — `dziri_binary_final`:** [Download from Google Drive](https://drive.google.com/drive/folders/1605F74hfUk_u9llULpVqkqYP1JTvPR-R?usp=sharing)
- **LoRA adapter — `lora_dziri_final`:** [Download from Google Drive](https://drive.google.com/drive/folders/1Cko0sAft-glMrVdp8JevQyR0fEzLQI0-?usp=sharing)

The LoRA adapter must be loaded with its compatible base model. Configure the local model paths in the backend before starting the API.

## Technology stack

| Area | Technologies |
|---|---|
| Frontend | React.js, Material UI (MUI) |
| Backend | Python, FastAPI |
| Language model | DziriBERT |
| Fine-tuning | LoRA |
| Deep learning | PyTorch |
| Semi-supervised labelling | Soft voting |
| Generative explanations | Google Gemini API |
| Data collection | Apify API |
| Experimentation | Jupyter Notebook |
| Deployment | Vercel, Render |

## Presentation

The project presentation PDF is available in the `presentation/` directory.

You can also view the full animated presentation on Canva:

**[View the DZ-SafeSpeech presentation](https://www.canva.com/design/DAGlrtvRKsg/oCi1Y80cxfHNf-Qs8HAdGQ/view?utm_content=DAGlrtvRKsg&utm_campaign=designshare&utm_medium=link2&utm_source=uniquelinks&utlId=h878f91e468)**

---

## Authors

- **Maher Nedjem Eddine Saad Azzem** — [GitHub](https://github.com/MaherNedjmou)
- **Mohamed Seif Khennaoui**
- **Amina Kherrib**
- **Naoufel Lekikot**
- **Sami Nouicer**

---

*DZ-SafeSpeech — Hate speech detection for Arabic, Algerian dialect, and Arabizi.*
