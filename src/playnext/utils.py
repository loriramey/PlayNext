import logging
import yaml
from pathlib import Path

def load_yaml(p: str | Path) -> dict:
    with open(p, "r") as f:
        return yaml.safe_load(f)

def get_logger(name: str = "playnext"):
    return logging.getLogger(name)
