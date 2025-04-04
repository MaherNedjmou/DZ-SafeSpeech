import torch
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, precision_recall_fscore_support
from transformers import AutoTokenizer, AutoModelForSequenceClassification, Trainer, TrainingArguments, EarlyStoppingCallback
import torch.nn as nn
from datasets import Dataset

# ✅ Step 1: Check GPU and setup
device = "cuda" if torch.cuda.is_available() else "cpu"
print(f"Using device: {device}")

# ✅ Step 2: Load and preprocess data with class balance check
def load_and_prepare_data():
    hate_df = pd.read_csv("hate_speech.csv", skiprows=1, names=["text", "label"])
    non_hate_df = pd.read_csv("non_hate_speech.csv", skiprows=1, names=["text", "label"])
    
    hate_df["label"] = 1
    non_hate_df["label"] = 0
    
    df = pd.concat([hate_df, non_hate_df], ignore_index=True)
    hate_ratio = len(non_hate_df) / len(hate_df)
    
    print("\nClass Distribution:")
    print(df["label"].value_counts())
    print(f"\nLoaded {len(df)} total samples.")
    print(f"Class weights - Non-hate: 1.0, Hate: {hate_ratio:.2f}")
    
    return df, hate_ratio

df, hate_ratio = load_and_prepare_data()
class_weights = torch.tensor([1.0, hate_ratio]).to(device)

# ✅ Step 3: Split data with stratification
train_df, val_df = train_test_split(
    df, 
    test_size=0.2, 
    random_state=42,
    stratify=df["label"]
)

# ✅ Step 4: Load DziriBERT Tokenizer & Model
MODEL_NAME = "alger-ia/dziribert"
print(f"\nLoading model: {MODEL_NAME}")

tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)

model = AutoModelForSequenceClassification.from_pretrained(
    MODEL_NAME,
    num_labels=2
).to(device)

model.loss_fct = nn.CrossEntropyLoss(weight=class_weights)

# ✅ Step 5: Create datasets
train_dataset = Dataset.from_pandas(train_df)
val_dataset = Dataset.from_pandas(val_df)

def tokenize_function(examples):
    return tokenizer(examples["text"], truncation=True, padding="max_length", max_length=128)

train_dataset = train_dataset.map(tokenize_function, batched=True)
val_dataset = val_dataset.map(tokenize_function, batched=True)
train_dataset.set_format(type='torch', columns=['input_ids', 'attention_mask', 'label'])
val_dataset.set_format(type='torch', columns=['input_ids', 'attention_mask', 'label'])

print("\nDatasets are ready for training!")

# ✅ Compute Metrics
def compute_metrics(eval_pred):
    logits, labels = eval_pred
    predictions = torch.argmax(torch.tensor(logits), dim=-1).numpy()
    precision, recall, f1, _ = precision_recall_fscore_support(labels, predictions, average='weighted')
    acc = accuracy_score(labels, predictions)
    return {"accuracy": acc, "precision": precision, "recall": recall, "f1": f1}

# ✅ Step 6: Define training arguments
training_args = TrainingArguments(
    output_dir="./results",
    num_train_epochs=5,
    per_device_train_batch_size=32,
    per_device_eval_batch_size=32,
    learning_rate=3e-5,
    warmup_ratio=0.1,
    weight_decay=0.01,
    evaluation_strategy="steps",
    eval_steps=500,
    save_strategy="steps",
    load_best_model_at_end=True,
    metric_for_best_model="f1",
    greater_is_better=True,
    logging_steps=100,
    seed=42,
    fp16=True,
    gradient_accumulation_steps=2,
    report_to="tensorboard"
)

# ✅ Step 7: Create Trainer with Early Stopping
trainer = Trainer(
    model=model,
    args=training_args,
    train_dataset=train_dataset,
    eval_dataset=val_dataset,
    compute_metrics=compute_metrics,
    callbacks=[EarlyStoppingCallback(early_stopping_patience=2)]
)

# ✅ Step 8: Train the model
print("\nStarting training...")
trainer.train()

# ✅ Step 9: Save the best model
model.save_pretrained("./dziri_hate_speech_model")
tokenizer.save_pretrained("./dziri_hate_speech_model")
trainer.save_state()
print("\n✅ Model trained and saved!")

# ✅ Step 10: Final Evaluation
print("\nFinal Evaluation Results:")
eval_results = trainer.evaluate(val_dataset)
for key, value in eval_results.items():
    print(f"{key}: {value:.4f}")
