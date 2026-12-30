import logging
import re
import sys
import time

from pathlib import Path

import click

logging.disable()
from src import generator
from util.definitions import DATA_PATH, OUTPUT_PATH


@click.command()
@click.option(
    "-i",
    "--input",
    "input_file",
    help="Path to the input file inside input path. Must be of types: [pdf]",
)
@click.option(
    "-o",
    "--output",
    "output_file",
    help="Path to the outputed file inside output path. Must be a pdf",
)
def tably(input_file, output_file):
    input_path = Path(input_file)
    output_path = Path(output_file)

    try:
        input_path: Path = _validate_input(input_file)
    except Exception as e:
        click.echo(e)
        sys.exit(1)

    try:
        output_path: Path = _validate_output(output_file)
    except Exception as e:
        click.echo(e)
        sys.exit(1)

    zero = time.time()

    try:
        generator.from_pdf(input_path, output_path)
    except Exception as e:
        click.echo(f"{output_path.name} was not generated")
        click.echo(f"Output path: {output_path}\nInput path: {input_path}")
        click.echo(f"Error: {e}")
        sys.exit(1)

    elapsed_time = time.time() - zero
    click.echo(f"{output_path.name} generated in {elapsed_time:.2f}s")


def _validate_input(input_file: str) -> Path:
    input_path = DATA_PATH / Path(input_file)

    if not input_path.exists():
        raise FileNotFoundError(
            f"Given path: {input_path} does not exist. Specify an existing path to an exisiting file"
        )
    if input_path.is_dir():
        raise IsADirectoryError(
            f"Given path: {input_path} leads to a directory. Specify a path to a PDF file"
        )
    if not input_path.name.endswith(".pdf"):
        ext = input_path.name.split(".")[-1]
        raise ValueError(f"Expected PDF file. Got {ext.upper()}")

    return input_path


def _validate_output(output_file: str) -> Path:
    output_path = OUTPUT_PATH / Path(output_file.strip())

    if output_path.is_dir():
        raise IsADirectoryError(
            "Given path leads to a directory. Specify a path to a PDF file"
        )
    if str(output_path).endswith("/"):
        raise IsADirectoryError(
            "Given path leads to a non existing directory. Specify a path to a PDF file"
        )
    if "\\" in output_path.name:
        raise ValueError("Filename cannot contain '\\' (backward-slash) character")
    if output_path.name.endswith("."):
        raise ValueError("Filename cannot end with '.' (dot) character")

    ext = output_path.name.split(".")[-1]
    if re.match(r"([a-zA-Z0-9]+)\.{1}([a-zA-Z0-9]+)", output_path.name) is not None:
        if ext != "pdf":
            raise ValueError(f"Expected PDF file. Got {ext.upper()}")
    # elif re.match(r"([a-zA-Z0-9]*)\.+$", output_path.name) is not None:
    #     raise ValueError("Expected PDF file. Got no extension")
    else:
        output_path = Path(output_path.as_posix() + ".pdf")

    return output_path


if __name__ == "__main__":
    tably()
