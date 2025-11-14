import hydra
from omegaconf import OmegaConf, DictConfig
from hydra.core.global_hydra import GlobalHydra

from hydra_runner import HydraRunner


@hydra.main(config_path="conf", config_name="config", version_base=None)
def main(cfg: DictConfig):

    OmegaConf.set_struct(cfg, False)

    if cfg.pretty_print:
        print(OmegaConf.to_yaml(cfg))

    runner = HydraRunner(cfg)
    runner.run()

    GlobalHydra.get_state().clear()
    return 0


if __name__ == "__main__":
    main()
