from gliner import GLiNER


def build_model(config: dict):
    model_name = config["model"]["pretrained_model"]
    return GLiNER.from_pretrained(model_name)
