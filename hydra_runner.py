from trainer import Trainer


class HydraRunner:
    def __init__(self, cfg):
        self.cfg = cfg

    def run(self):
        mode = self.cfg.mode

        trainer = Trainer(self.cfg)

        if mode == "train":
            trainer.train()

        elif mode == "eval":
            trainer.eval()

        else:
            raise ValueError(f"Unknown mode: {mode}")
