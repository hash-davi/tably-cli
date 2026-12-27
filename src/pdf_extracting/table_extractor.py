from sys import exc_info
import logging
import pathlib
import pdfplumber
import polars as pl

from pdfplumber.utils.exceptions import PdfminerException
from polars.exceptions import ColumnNotFoundError
from util import generators
from util.log import log_object, log_separator
from util.system import exit_program

current_path = pathlib.Path(__file__).parent

tabex_logger = generators.terminal_logger(__name__)

tabex_logger.info("Imported table_extractor module\n")


def from_sigaa_atestado_de_matricula(path: str) -> list[dict]:
    table = _loadtable(path)

    tabledf = pl.DataFrame(table[1:], list(map(str, table[0])), orient="row")
    tabex_logger.info("DataFrame created from extracted table")
    log_object(logging.DEBUG, "DataFrame:", tabex_logger, tabledf)

    _del_columns_inplace(["Cód.", "Turma", "Status"], tabledf)

    titlelist = _get_titlelist(tabledf["Componentes Curriculares/Docentes"])

    codelist = _get_codelist(tabledf["Horário"])

    tititups = _get_tititups(titlelist, codelist)

    tabex_logger.info("Info load successful")
    log_object(logging.DEBUG, "Info list obtained:", tabex_logger, tititups)
    log_separator(tabex_logger, 20)

    return tititups


def _format_title(title: str) -> str:
    log_object(logging.DEBUG, "Extracted title:", tabex_logger, repr(title))

    formatted = title.split("\n")[:-2]
    formatted = " ".join(formatted).strip().replace("  ", " ")

    tabex_logger.info("Title formatting successful")

    return formatted


def _loadtable(path: str) -> list[list[str | None]]:
    with pdfplumber.open(path) as pdf:
        tabex_logger.info("PDF opened")
        try:
            page = pdf.pages[0]
        except PdfminerException:
            tabex_logger.fatal(
                "Pages could not be recovered from PDF. Error message follows:",
                exc_info=True,
            )
            exit_program(tabex_logger, 1)

        log_object(logging.DEBUG, "Page object:", tabex_logger, page)

        tabex_logger.info("Extracting tables from loaded page...")
        try:
            table = page.find_tables()[0].extract()
            tabex_logger.info("Table 1 extraction successful")
        except Exception:
            tabex_logger.fatal("Table could not be extracted from page", exc_info=True)
            exit_program(tabex_logger, 1)

        log_object(logging.DEBUG, "Table 1:", tabex_logger, table)

    log_separator(tabex_logger, 10)

    return table


def _get_titlelist(classtitles: pl.Series) -> list[str]:
    tabex_logger.info("Extracting discipline titles from DataFrame...")

    titles: list[str] = []
    for i, title in enumerate(classtitles):
        ftitle: str = _format_title(title)
        titles.append(ftitle)

        log_object(logging.DEBUG, f"Title {i}:", tabex_logger, ftitle)

    log_separator(tabex_logger, 10)

    return titles


def _get_codelist(classcodes: pl.Series) -> list[list[str]]:
    tabex_logger.info("Extracting time codes from DataFrame...")

    codelist: list[list[str]] = []
    for i, t in enumerate(classcodes):
        codes = t.split(" ")[:-2]
        log_object(logging.DEBUG, f"Time codes {i}:", tabex_logger, codes)

        codelist.append(codes)

    log_separator(tabex_logger, 10)

    return codelist


def _get_tititups(titlelist: list[str], codelist: list[list[str]]) -> list[dict]:
    tabex_logger.info("Converting extracted info to list of dicts...")

    tititups: list[dict] = []
    for i in range(len(titlelist)):
        curr_dict = {"title": titlelist[i], "codes": codelist[i]}
        tititups.append(curr_dict)

        log_object(logging.DEBUG, f"Dict {i}:", tabex_logger, curr_dict)

    log_separator(tabex_logger, 10)

    return tititups


def _del_columns_inplace(columns: list[str], df: pl.DataFrame):
    tabex_logger.info("Droping unnecessary columns...")

    for column in columns:
        try:
            dropped: pl.Series = df.drop_in_place(column)
            log_object(logging.DEBUG, "Dropped column:", tabex_logger, dropped)
        except ColumnNotFoundError:
            tabex_logger.exception(
                f"Column {column} not found in table. Error message follows:"
            )


if __name__ == "__main__":
    from_sigaa_atestado_de_matricula(str(current_path / "sigaa.pdf"))
