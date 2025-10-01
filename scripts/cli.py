import json
import logging.config
from pathlib import Path

import typer
import yaml

app = typer.Typer(add_completion=False)

def load_settings(path: str = "configs/settings.example.yml") -> dict:
    with open(path, "r") as f:
        return yaml.safe_load(f)

@app.callback()
def main(
    settings: str = typer.Option("configs/settings.example.yml", help="Path to settings YAML")
):
    # optional: wire logging here if you want
    pass

@app.command()
def info():
    """Print basic environment info."""
    cfg = load_settings()
    typer.echo(json.dumps(cfg, indent=2))

if __name__ == "__main__":
    app()



'''
This is your “developer toolbelt” interface.
It wires up small one-shot commands you might want to run without spinning up the app.
Right now it does:
playnext --amazon "Quantum" --year 2013 --tag yourtag-20
→ prints the Amazon affiliate URL for that game.
playnext --ebay "Quantum" --year 2013
→ prints the eBay search URL.
Later it could grow to include things like:
playnext update-data → run pipelines/bgg_update.py.
playnext build-artifacts → recompute similarity matrices.
playnext search "Catan" → do a quick fuzzy lookup in your dataset.
So basically: a lightweight command-line harness for testing or running pipeline tasks without opening Python scripts directly.
'''