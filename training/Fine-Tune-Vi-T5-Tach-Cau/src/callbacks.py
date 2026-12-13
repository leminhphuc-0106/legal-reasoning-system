from transformers import TrainerCallback


class LossLoggingCallback(TrainerCallback):
    def __init__(self, log_every_steps=None):
        self.log_every_steps = log_every_steps

    def on_log(self, args, state, control, logs=None, **kwargs):
        if logs is None:
            return control

        step = state.global_step

        if "loss" in logs:
            print(
                f"[Step {step}] Training Loss: {logs['loss']:.4f} "
                f"(every {self.log_every_steps} steps)"
            )

        if "eval_loss" in logs:
            print(
                f"[Step {step}] Validation Loss: {logs['eval_loss']:.4f} "
                f"(every {self.log_every_steps} steps)"
            )

        return control
