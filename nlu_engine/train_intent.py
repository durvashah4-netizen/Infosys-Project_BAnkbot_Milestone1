# nlu_engine/train_intent.py

import json
import os
import logging
from transformers import (
    BertTokenizer,
    BertForSequenceClassification,
    Trainer,
    TrainingArguments
)
from datasets import Dataset

# =================================================
# ✅ LOGGING CONFIG (ROOT LOGGER – FORCE ENABLED)
# =================================================
LOG_DIR = "models/spacy_nlp"
LOG_FILE = os.path.join(LOG_DIR, "training.log")

os.makedirs(LOG_DIR, exist_ok=True)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    filename=LOG_FILE,
    filemode="a",
    force=True   # 🔥 VERY IMPORTANT for Streamlit + HF Trainer
)

# ✅ USE ROOT LOGGER ONLY
logger = logging.getLogger()

logger.info("🔥 FILE LOADED: train_intent.py")

# =================================================
# ✅ TRAIN CONFIG (AS YOU ALREADY HAD)
# =================================================
class TrainConfig:
    def __init__(self, epochs=3, batch_size=8, lr=2e-5):
        self.epochs = epochs
        self.batch_size = batch_size
        self.learning_rate = lr

# =================================================
# ✅ TRAIN MODEL FUNCTION
# =================================================
def train_model(config: TrainConfig = None):
    if config is None:
        config = TrainConfig()

    logger.info("===================================")
    logger.info("Training started")
    logger.info(
        f"Epochs={config.epochs}, "
        f"BatchSize={config.batch_size}, "
        f"LearningRate={config.learning_rate}"
    )

    # -----------------------------
    # Load intents
    # -----------------------------
    with open("nlu_engine/intents.json", "r", encoding="utf-8") as f:
        intents = json.load(f)

    texts = []
    labels = []

    label_map = {intent: idx for idx, intent in enumerate(intents)}

    for intent, examples in intents.items():
        for ex in examples:
            texts.append(str(ex))
            labels.append(label_map[intent])

    dataset = Dataset.from_dict({
        "text": texts,
        "label": labels
    })

    # -----------------------------
    # Tokenizer
    # -----------------------------
    tokenizer = BertTokenizer.from_pretrained("bert-base-uncased")

    def tokenize(batch):
        return tokenizer(
            batch["text"],
            truncation=True,
            padding="max_length"
        )

    dataset = dataset.map(tokenize, batched=True)

    # -----------------------------
    # Model
    # -----------------------------
    model = BertForSequenceClassification.from_pretrained(
        "bert-base-uncased",
        num_labels=len(label_map)
    )

    # -----------------------------
    # Training Arguments
    # -----------------------------
    args = TrainingArguments(
        output_dir="models/intent_model",
        per_device_train_batch_size=config.batch_size,
        num_train_epochs=config.epochs,
        learning_rate=config.learning_rate,
        logging_steps=10,
        save_steps=500,
        report_to="none"   # ✅ avoid HF trying wandb etc
    )

    # -----------------------------
    # Trainer
    # -----------------------------
    trainer = Trainer(
        model=model,
        args=args,
        train_dataset=dataset
    )

    # =============================del models\spacy_nlp\training.log

    # ✅ ACTUAL TRAINING + LOGS
    logger.info("Calling trainer.train()")
    trainer.train()
    logger.info("Training finished successfully ✅")

    # -----------------------------
    # Save model
    # -----------------------------
    trainer.save_model("models/intent_model")
    tokenizer.save_pretrained("models/intent_model")
    logger.info("Model saved successfully ✅")
