import click
from datetime import datetime

@click.command("date")
def tdy_date():
    print(datetime.now())