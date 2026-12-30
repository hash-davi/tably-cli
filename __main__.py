import logging
import pathlib
import time

import click

logging.disable()
from src import generator


@click.command()
@click.option(
    "-i",
    "--input",
    "input_file",
    help="Path to the input file. Must be of types: [pdf]",
)
@click.option(
    "-o", "--output", "output_file", help="Path to the output file. Must be a pdf"
)
def tably(input_file, output_file):
    input_path = pathlib.Path(input_file)
    output_path = pathlib.Path(output_file)

    zero = time.time()

    generator.from_pdf(input_path, output_path)

    elapsed_time = time.time() - zero
    click.echo(f"{output_path.name} generated in {elapsed_time:.2f}s")


# def main():
#     in_p = input("")
#     out_p = input("Output: ")
#
#     input_path = pathlib.Path(in_p)
#
#     if not input_path.exists():
#         raise FileNotFoundError(
#             "Given path does not exist. Specify an existing path to a file"
#         )
#     if input_path.is_dir():
#         raise IsADirectoryError(
#             "Given path leads to a directory. Specify a path to a PDF file"
#         )
#     if not input_path.name.endswith(".pdf"):
#         ext = input_path.name.split(".")[-1]
#         raise ValueError(f"Expected PDF file. Got {ext.upper()}")
#
#     output_path = pathlib.Path(out_p)
#
#     if output_path.is_dir():
#         raise IsADirectoryError(
#             "Given path leads to a directory. Specify a path to a PDF file"
#         )
#     if out_p.endswith("/"):
#         raise IsADirectoryError(
#             "Given path leads to a non existing directory. Specify a path to a PDF file"
#         )
#
#     if len(output_path.name.split(".")) <= 1:
#         output_path = pathlib.Path(out_p + ".pdf")
#
#     ext = output_path.name.split(".")[-1]
#     if ext != "pdf":
#         raise ValueError(f"Expected PDF file. Got {ext.upper()}")
#
#     generator.from_pdf(input_path, output_path)


if __name__ == "__main__":
    tably()
