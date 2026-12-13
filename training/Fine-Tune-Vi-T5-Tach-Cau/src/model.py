import torch
from transformers import AutoModelForSeq2SeqLM

from config import config


def build_model():
    model = AutoModelForSeq2SeqLM.from_pretrained(
        config.MODEL_NAME,
        torch_dtype=torch.bfloat16,
        device_map="auto",
        trust_remote_code=True,
    )
    model.config.use_cache = False
    return model
