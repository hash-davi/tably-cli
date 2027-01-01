import click

from cli.create import create


@click.group()
def tably():
    pass


tably.add_command(create)
