import sys
import time
from pathlib import Path

import click

import generator
from util.validation import _validate_input, _validate_output


@click.command()
@click.argument(
    "input_file",
    help="Path to the input file inside input path. Must be of types: [pdf]",
)
@click.argument(
    "output_file",
    help="Path to the outputed file inside output path. Must be a pdf",
)
def create(input_file, output_file):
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
