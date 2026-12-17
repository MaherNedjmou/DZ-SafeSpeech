# DZ-SafeSpeech

**An AI-powered platform for detecting hate speech in Arabic text, with a focus on Algerian Arabic and Arabizi.**

DZ-SafeSpeech combines a fine-tuned **DziriBERT** text-classification model with a **LoRA adapter** to identify hate speech in user-provided text. The project brings the trained models together with a React frontend and a FastAPI backend to provide an accessible text-analysis experience.

The system is designed around three language varieties:

- **Modern Standard Arabic**
- **Algerian Arabic (Darija)**
- **Arabizi** (Algerian Arabic written using Latin characters and numbers)

---

## Table of contents

- [Project overview](#project-overview)
- [Key capabilities](#key-capabilities)
- [System architecture](#system-architecture)
- [Repository structure](#repository-structure)
- [Models and training workflow](#models-and-training-workflow)
- [Datasets](#datasets)
- [Running the notebooks](#running-the-notebooks)
- [Downloading the trained models](#downloading-the-trained-models)
- [Technology stack](#technology-stack)
- [Presentation](#presentation)

---

## Project overview

Online hate speech detection remains challenging in Arabic, particularly when dealing with dialectal expressions, informal spelling, and Arabizi. DZ-SafeSpeech focuses on this challenge by using a language model adapted to Algerian Arabic.

The repository contains the model-training notebooks, datasets, application source code, and project presentation. The application connects a React-based user interface to a FastAPI service that loads the trained classification model and processes submitted text.

## Key capabilities

- Detects hate speech in Arabic text, including Algerian Arabic and Arabizi.
- Provides a binary classification: **hate speech** or **non-hate speech**.
- Produces a confidence score for the prediction.
- Highlights words identified by the system as potentially hateful.
- Provides additional information about detected hate speech, including its category and an explanation.
- Supports Arabic, French, and English for the explanatory output.

*Note: Model predictions are automated and should be interpreted as assistance for analysis, not as a definitive judgment about a person or a text.*

## System architecture

The project is organized into three main parts:

1. **Frontend — React:** provides the user interface for submitting text and viewing the analysis.
2. **Backend — FastAPI:** exposes the API, loads the trained model, performs inference, and prepares the analysis results.
3. **Model — DziriBERT + LoRA:** performs the underlying hate-speech classification.

The backend also integrates Gemini for generating additional explanatory information about detected hate speech.

## Repository structure

```text
DZ-SafeSpeech/
│
├── Backend_Frontend/
│   ├── frontend_wanlp/       # React frontend application
│   └── hate_speech_api/      # FastAPI backend service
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

## Models and training workflow

The model workflow consists of two stages. Run the notebooks in the following order.

### 1. Base model — `dziri_binary_final`

The first notebook, `model/dziri_binary_final.ipynb`, trains the base binary classification model using:

- `hate_final.csv`
- `normal_final.csv`

This model provides the foundation for the subsequent LoRA fine-tuning stage.

### 2. LoRA fine-tuning — `lora_dziri_final`

The second notebook, `model/lora_dziri_final.ipynb`, loads the trained base model and applies LoRA fine-tuning using:

- `nohate_balance`
- `hate_balance`
- `balanced_soft_vote`

The resulting adapter is intended to be used with the corresponding base model.

## Datasets

The repository includes the datasets used throughout the training workflow:

| Dataset | Purpose |
|---|---|
| `hate_final.csv` | Hate-speech samples for base-model training |
| `normal_final.csv` | Non-hate-speech samples for base-model training |
| `nohate_balance` | Non-hate-speech data for LoRA fine-tuning |
| `hate_balance` | Hate-speech data for LoRA fine-tuning |
| `balanced_soft_vote` | Balanced dataset used in the LoRA training workflow |

Please refer to the notebooks for the preprocessing, training, and evaluation steps applied to each dataset.

## Running the notebooks

The notebooks are located in the `model/` directory. You can run them using Jupyter Notebook or JupyterLab.

1. Clone the repository:
   ```bash
   git clone https://github.com/MaherNedjmou/DZ-SafeSpeech.git
   cd DZ-SafeSpeech
   ```

2. Install the Python dependencies required by the notebooks and ensure that your environment supports the required PyTorch and Hugging Face libraries.

3. Open the `model/` directory in Jupyter.

4. Run `dziri_binary_final.ipynb` first and allow the base model training and saving steps to complete.

5. Run `lora_dziri_final.ipynb` to load the base model and train the LoRA adapter.

**Important:** The second notebook depends on the base model produced by the first notebook. Keep the generated model directory available at the path expected by the notebook.

## Downloading the trained models

If you only want to use the trained model files rather than reproduce the training process, you can download them here:

- **Base model — `dziri_binary_final`:** [Download from Google Drive](https://drive.google.com/drive/folders/1605F74hfUk_u9llULpVqkqYP1JTvPR-R?usp=sharing)
- **LoRA adapter — `lora_dziri_final`:** [Download from Google Drive](https://drive.google.com/drive/folders/1Cko0sAft-glMrVdp8JevQyR0fEzLQI0-?usp=sharing)

Make sure to download both components and configure their paths in the backend before running the application.

## Technology stack

| Component | Technologies |
|---|---|
| Frontend | React |
| Backend | Python, FastAPI |
| NLP model | DziriBERT |
| Fine-tuning | LoRA, Hugging Face Transformers, PEFT |
| Deep learning | PyTorch |
| Generative explanations | Google Gemini API |
| Development and experimentation | Jupyter Notebook |

## Presentation

You can find the PDF presentation in the `presentation/` directory.

You can also view the full presentation, including animations and transitions, on Canva:

**[View the DZ-SafeSpeech presentation](https://www.canva.com/design/DAGlrtvRKsg/oCi1Y80cxfHNf-Qs8HAdGQ/view?utm_content=DAGlrtvRKsg&utm_campaign=designshare&utm_medium=link2&utm_source=uniquelinks&utlId=h878f91e468)**

---

## Author

**Maher Nedjem Eddine Saad Azzem**

- GitHub: [@MaherNedjmou](https://github.com/MaherNedjmou)

---

If you use or build upon this project, please consider citing or referencing the repository.
