import pathlib

import typst

from card_handling import colorizer, exporter, extractor
from pdf_extracting import table_extractor
from util.definitions import ROOT_PATH, OUTPUT_PATH


def from_pdf(input_path: pathlib.Path, output: pathlib.Path):
    output_path = OUTPUT_PATH / output

    infolist = table_extractor.from_sigaa_atestado_de_matricula(str(input_path))
    cardtable = extractor.dict_to_cardtable(infolist)
    colorized_cardtable = colorizer.colorize_cardtable(cardtable)

    exporter.cardtable_to_jsontable(
        colorized_cardtable, str(ROOT_PATH / "time_tables/")
    )

    try:
        typst.compile(ROOT_PATH / "main.typ", output_path)
    except FileNotFoundError as e:
        print(e)
