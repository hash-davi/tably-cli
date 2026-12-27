import itertools
import json
import pathlib
import shutil
import tempfile

from core.card import Card
from util.generators import terminal_logger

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

    exp_logger.info(f"{'-' * 20}")
    exp_logger.info(f"Output path is set to {workpath}")

    exp_logger.info("Flattening cardtable...")
    cardlist = list(itertools.chain.from_iterable(cardtable))
    exp_logger.info("Flattening succeded")

    exp_logger.info("Creating jsontable...")
    try:
        with open(workpath, "w") as jsontable:
            json.dump(cardlist, jsontable)
        exp_logger.info("Jsontable creation successful")

        return workpath
    except Exception:
        exp_logger.exception("Jsontable was not created. Error message follows:")
    exp_logger.info(f"{'-' * 20}\n")

    return None
