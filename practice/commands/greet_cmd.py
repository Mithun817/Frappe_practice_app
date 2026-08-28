import click

@click.command("greet")
def greet_function():
    print("Hello user :)")
