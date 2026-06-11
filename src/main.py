import logging
import os
import shutil
from pathlib import Path

import click

from const import (
    DEPENDENCIES_PATH,
    RUN_SCRIPT,
    RUN_SCRIPT_FILENAME,
    TEMPLATE_PATH,
)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
)
logger = logging.getLogger(__name__)


@click.group()
def cli():
    """Project management CLI toolkit."""
    additional_paths = [
        str(DEPENDENCIES_PATH / "node"),
        str(DEPENDENCIES_PATH / "python"),
        str(DEPENDENCIES_PATH / "uv"),
        str(DEPENDENCIES_PATH / "make" / "bin"),
    ]
    current_path = os.environ.get("PATH", "")
    os.environ["PATH"] = os.pathsep.join(additional_paths) + os.pathsep + current_path


@cli.command()
@click.argument("target", type=Path)
def init(target: Path):
    """Initialize a new project folder and copy dependencies."""
    logger.info("Initializing project at %s", target)
    shutil.copytree(TEMPLATE_PATH, target, dirs_exist_ok=False)
    with (target / RUN_SCRIPT_FILENAME).open("w", encoding="utf-8") as file:
        file.write(RUN_SCRIPT.format(path=DEPENDENCIES_PATH))
    logger.info("Project initialized successfully")


if __name__ == "__main__":
    cli()
