import json
import os

from datasets import Dataset
from transformers import AutoTokenizer

from config import config


def load_data(dataset_path):
    dataset = []
    for filename in os.listdir(dataset_path):
        if filename.endswith(".json"):
            file_path = os.path.join(dataset_path, filename)
            with open(file_path, "r", encoding="utf-8") as f:
                dataset.extend(json.load(f))
    return dataset


def is_valid(example):
    return (
        example["input"] is not None
        and example["output"] is not None
        and str(example["input"]).strip() != ""
        and str(example["output"]).strip() != ""
    )


def format_target(output):
    return output.replace("\n", "|||")


def build_tokenizer():
    tokenizer = AutoTokenizer.from_pretrained(
        config.MODEL_NAME,
        trust_remote_code=True,
    )
    if tokenizer.pad_token is None:
        tokenizer.pad_token = tokenizer.eos_token
    tokenizer.padding_side = "right"
    return tokenizer


def make_preprocess(tokenizer):
    def preprocess(example):
        source = example["input"]
        target = format_target(example["output"])

        model_inputs = tokenizer(
            source,
            max_length=config.MAX_LENGTH,
            truncation=True,
        )
        labels = tokenizer(
            text_target=target,
            max_length=config.MAX_LENGTH,
            truncation=True,
        )
        model_inputs["labels"] = labels["input_ids"]
        return model_inputs

    return preprocess


def build_datasets(tokenizer):
    train_dataset = Dataset.from_list(load_data(config.DATA_TRAIN_PATH))
    test_dataset = Dataset.from_list(load_data(config.DATA_TEST_PATH))

    train_dataset = train_dataset.filter(is_valid)
    test_dataset = test_dataset.filter(is_valid)

    preprocess = make_preprocess(tokenizer)
    train_dataset = train_dataset.map(
        preprocess,
        remove_columns=train_dataset.column_names,
    )
    test_dataset = test_dataset.map(
        preprocess,
        remove_columns=test_dataset.column_names,
    )
    return train_dataset, test_dataset
