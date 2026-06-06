import click
from core.parser import get_last_n_commands
from utils.clipboard import copy_to_clipboard


@click.command()
@click.argument("n", type=int)
def cli(n):
    """Tcpy: Copy the last N terminal commands to your clipboard."""

    # 1. Fetch data from our parser
    lines = get_last_n_commands(n)

    # 2. Join lines into a single string
    text_to_copy = "".join(lines)

    # 3. Send to clipboard
    if copy_to_clipboard(text_to_copy):
        click.echo(f"Successfully copied the last {n} entries to your clipboard!")
    else:
        click.echo("Failed to copy to clipboard.")


if __name__ == "__main__":
    cli()
