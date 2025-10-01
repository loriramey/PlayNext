# src/playnext/data_io.py

"""
data_io.py — Centralized I/O helpers for PlayNext

Purpose:
    Define a single entry point for reading and writing data files.
    Pipelines use this module to load raw data, save processed outputs,
    and publish versioned artifacts. The engine (runtime / API) reads
    artifacts from here only.

Key Features:
    - Canonical paths for raw, processed, and artifact files
    - Unified read/write for Parquet (preferred) and CSV
    - Atomic writes (temp file → move) to prevent corruption
    - Optional validators for schema checks before saving
    - Versioned filenames (e.g., topn_similarity_v1.parquet)

Usage Examples:
    from playnext import data_io

    # pipeline step
    df = data_io.load_raw("bgg_dump")
    clean = transform(df)
    data_io.save_processed(clean, "bgg_clean", version="2025-09-22")

    # artifact creation
    sim = build_similarity(clean)
    data_io.save_artifact(sim, "topn_similarity", version="1")

    # runtime
    topn = data_io.load_artifact("topn_similarity", version="1")
"""


from __future__ import annotations
from pathlib import Path
from typing import Callable, Literal, Optional
import pandas as pd
import tempfile
import shutil

Root = Path(__file__).resolve().parents[2]
DATA_RAW = Root / "data" / "raw"
DATA_PROC = Root / "data" / "processed"
ARTIFACTS = Root / "artifacts"

Kind = Literal["raw", "processed", "artifact"]

def path_for(kind: Kind, name: str, ext: str = "parquet", version: Optional[str] = None) -> Path:
    """
    Resolve a canonical path for data files. Centralizes layout and naming.
    """
    base = {"raw": DATA_RAW, "processed": DATA_PROC, "artifact": ARTIFACTS}[kind]
    stem = f"{name}" if version is None else f"{name}_v{version}"
    return base / f"{stem}.{ext}"

def read_df(p: Path | str) -> pd.DataFrame:
    """
    Unified reader. Parquet preferred, CSV fallback.
    """
    p = Path(p)
    if not p.exists():
        raise FileNotFoundError(p)
    if p.suffix == ".parquet":
        return pd.read_parquet(p)
    return pd.read_csv(p)

def write_df(
    df: pd.DataFrame,
    p: Path | str,
    *,
    validate: Optional[Callable[[pd.DataFrame], None]] = None,
    overwrite: bool = True,
        ) -> Path:
    """
    Atomic write with optional validator. Creates parent dirs.
    """
    p = Path(p)
    p.parent.mkdir(parents=True, exist_ok=True)
    if p.exists() and not overwrite:
        raise FileExistsError(p)

    if validate:
        validate(df)

    # atomic temp write then move
    with tempfile.NamedTemporaryFile(delete=False, dir=p.parent, suffix=p.suffix) as tmp:
        tmp_path = Path(tmp.name)
    try:
        if p.suffix == ".parquet":
            df.to_parquet(tmp_path, index=False)
        elif p.suffix == ".csv":
            df.to_csv(tmp_path, index=False)
        else:
            raise ValueError(f"Unsupported extension: {p.suffix}")
        shutil.move(str(tmp_path), str(p))
    finally:
        tmp_path.exists() and tmp_path.unlink(missing_ok=True)
    return p

# Convenience wrappers for pipelines and engine
def load_raw(name: str) -> pd.DataFrame:
    return read_df(path_for("raw", name))

def save_processed(df: pd.DataFrame, name: str, *, version: Optional[str] = None) -> Path:
    return write_df(df, path_for("processed", name, version=version))

def load_artifact(name: str, *, version: Optional[str] = None) -> pd.DataFrame:
    return read_df(path_for("artifact", name, version=version))

def save_artifact(df: pd.DataFrame, name: str, *, version: Optional[str] = None) -> Path:
    return write_df(df, path_for("artifact", name, version=version))

def list_artifacts(pattern: str = "*.parquet") -> list[Path]:
    return sorted(ARTIFACTS.glob(pattern))


"""
Pipeline helpers
load_raw(name): read_df(path_for("raw", name)).
save_processed(df, name, version=None): writes to data/processed.
load_artifact(name, version=None): engine-side read.
save_artifact(df, name, version=None): pipeline write.
list_artifacts(pattern="*.parquet"): discover available artifacts.


Usage pattern
Pipelines:
df = load_raw("bgg_dump")
transforms…
save_processed(df, "bgg_clean", version="2025-09-22")
build similarity/top-N…
save_artifact(sim, "topn_similarity", version="1")
Engine/API:
topn = load_artifact("topn_similarity", version="1")


Error behavior
Missing path → FileNotFoundError.
Unknown extension → ValueError.
Existing file with overwrite=False → FileExistsError.
Validator failure → whatever the validator raises, no file written.


"""
