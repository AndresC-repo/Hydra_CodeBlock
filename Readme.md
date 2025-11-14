# Hydra_CodeBlock

A minimal, drop-in Hydra workflow you can embed into any ML project.  
It provides a clean structure for configuration management, experiment control, and easy integration with your own model, dataloader, or training logic.

---

## Structure
```
Hydra_CodeBlock/
│
├── main.py
├── hydra_runner.py
├── trainer.py
│
└── conf/
├── config.yaml
├── train.yaml
├── eval.yaml
└── paths.yaml
```

## Usage

### Train
```bash
python3 main.py mode=train
```

```bash
python3 main.py mode=eval
```
### Override parameters
```bash
python3 main.py train.epochs=50 train.lr=0.001 paths.train_data=/tmp/data
```

### Integrating Into  Project
1.  Copy the full Hydra_CodeBlock/ directory into your repository.

2.  Edit trainer.py to connect your own model, dataloader, optimizer, etc.

3.  Update files in conf/ with your dataset paths, hyperparameters, and experiment settings.


### Features
* Hydra config composition

* Clean train/eval separation

* Easy command-line overrides

* Minimal and extendable design

* Works with any NN or pipeline

### Documentation
Hydra documentation: https://hydra.cc/docs/intro