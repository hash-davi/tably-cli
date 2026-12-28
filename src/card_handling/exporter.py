import itertools
import logging
import json
import pathlib
import shutil
import tempfile

from core.card import Card
from util.generators import terminal_logger
from util.log import log_object, log_separator

current_path = pathlib.Path(__file__).parent

exp_logger = terminal_logger(__name__)

exp_logger.info("Imported exporter module")


def card_to_json(table: Card, path: str = str(current_path)) -> str:
    assert type(table["title"]) == str
    filename: str = table["title"]
    output_dir = pathlib.Path(path)

    if output_dir.is_dir():
        files = [x.name for x in output_dir.iterdir()]

        if filename + ".json" in files:
            filename += f" ({files.count(filename + '.json')})"

    output_path = f"{output_dir / filename}.json"

    with open(output_path, "w") as table_json:
        json.dump(table, table_json, indent="\t")

    return output_path


def cardlist_to_zip(cardlist: list[Card], output_path: str = str(current_path)) -> str:
    workpath = pathlib.Path(output_path) / "cards"

    with tempfile.TemporaryDirectory() as tmp_dir:
        for card in cardlist:
            card_to_json(card, tmp_dir)

        shutil.make_archive(str(workpath), "zip", tmp_dir)

    return str(workpath) + ".zip"


def cardtable_to_zip(
    cardtable: list[list[Card]], output_path: str = str(current_path)
) -> str:
    folder_name = "cards"
    workpath = pathlib.Path(output_path) / folder_name

    with tempfile.TemporaryDirectory() as tmp_dir:
        for cardlist in cardtable:
            for card in cardlist:
                card_to_json(card, tmp_dir)

        shutil.make_archive(str(workpath), "zip", tmp_dir)

    return str(workpath) + ".zip"


def cardtable_to_jsontable(
    cardtable: list[list[Card]], output_path: str = str(current_path)
) -> str | None:
    filename = "cards"
    workpath = output_path + f"/{filename}.json"

    log_separator(exp_logger, 20)
    exp_logger.info(f"Output path is set to {workpath}")

    cardlist = list(itertools.chain.from_iterable(cardtable))
    log_object(logging.DEBUG, "Cardlist flattened:", exp_logger, cardlist)

    exp_logger.info("Creating jsontable...")
    try:
        with open(workpath, "w") as jsontable:
            json.dump(cardlist, jsontable)
        exp_logger.info(f"Jsontable created at {workpath}")
        log_separator(exp_logger, 20)

        return workpath
    except Exception:
        exp_logger.exception("Jsontable was not created. Error message follows:")
    log_separator(exp_logger, 20)

    return None
