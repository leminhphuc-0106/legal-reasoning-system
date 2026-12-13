import math

from transformers import (
    DataCollatorForSeq2Seq,
    Seq2SeqTrainer,
    Seq2SeqTrainingArguments,
)

from config import config
from src.callbacks import LossLoggingCallback
from src.data import build_datasets, build_tokenizer
from src.model import build_model


def compute_total_steps(num_train_samples):
    num_batches = math.ceil(
        num_train_samples / config.PER_DEVICE_TRAIN_BATCH_SIZE
    )
    steps_per_epoch = max(
        num_batches // config.GRADIENT_ACCUMULATION_STEPS,
        1,
    )
    return steps_per_epoch * config.NUM_TRAIN_EPOCHS


def compute_logging_steps(total_steps):
    return max(1, total_steps // config.LOGGING_FRACTION)


def build_training_args(log_steps):
    return Seq2SeqTrainingArguments(
        output_dir=config.CHECKPOINT_DIR,
        num_train_epochs=config.NUM_TRAIN_EPOCHS,
        per_device_train_batch_size=config.PER_DEVICE_TRAIN_BATCH_SIZE,
        per_device_eval_batch_size=config.PER_DEVICE_EVAL_BATCH_SIZE,
        gradient_accumulation_steps=config.GRADIENT_ACCUMULATION_STEPS,
        optim="adamw_torch",
        lr_scheduler_type=config.LR_SCHEDULER_TYPE,
        learning_rate=config.LEARNING_RATE,
        weight_decay=config.WEIGHT_DECAY,
        warmup_ratio=config.WARMUP_RATIO,
        logging_strategy="steps",
        logging_steps=log_steps,
        eval_strategy="steps",
        eval_steps=log_steps,
        save_strategy="epoch",
        save_total_limit=config.SAVE_TOTAL_LIMIT,
        predict_with_generate=config.PREDICT_WITH_GENERATE,
        fp16=False,
        bf16=config.USE_BF16,
        gradient_checkpointing=True,
        report_to=config.REPORT_TO,
    )


def run_training(resume_from_checkpoint=None):
    tokenizer = build_tokenizer()
    train_dataset, test_dataset = build_datasets(tokenizer)

    total_steps = compute_total_steps(len(train_dataset))
    log_steps = compute_logging_steps(total_steps)

    print(f"Train samples: {len(train_dataset)}")
    print(f"Test samples: {len(test_dataset)}")
    print(f"Total training steps: {total_steps}")
    print(
        "Train/Validation loss will be printed every "
        f"{log_steps} steps (1/{config.LOGGING_FRACTION} of total steps)."
    )

    model = build_model()

    training_args = build_training_args(log_steps)

    data_collator = DataCollatorForSeq2Seq(
        tokenizer=tokenizer,
        model=model,
        padding=True,
        label_pad_token_id=-100,
        return_tensors="pt",
    )

    trainer = Seq2SeqTrainer(
        model=model,
        args=training_args,
        train_dataset=train_dataset,
        eval_dataset=test_dataset,
        data_collator=data_collator,
        callbacks=[LossLoggingCallback(log_every_steps=log_steps)],
    )

    trainer.train(resume_from_checkpoint=resume_from_checkpoint)

    trainer.model.save_pretrained(config.SAVE_PATH)
    tokenizer.save_pretrained(config.SAVE_PATH)
    print(f"Saved model to: {config.SAVE_PATH}")

    return {
        "trainer": trainer,
        "tokenizer": tokenizer,
        "model": model,
        "train_dataset": train_dataset,
        "test_dataset": test_dataset,
        "data_collator": data_collator,
        "total_steps": total_steps,
        "log_steps": log_steps,
    }
