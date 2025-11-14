class Trainer:
    def __init__(self, cfg):
        self.cfg = cfg

        # Attach your model, dataloader, optimizer, etc here
        # Example:
        # self.model = YourModel(cfg.model)
        # self.train_loader = make_loader(cfg.paths.train_data)

    def train(self):
        print("Training...")
        print(f"epochs: {self.cfg.train.epochs}")
        print(f"lr: {self.cfg.train.lr}")

    def eval(self):
        print("Evaluating...")
        print(f"Eval data: {self.cfg.paths.eval_data}")
