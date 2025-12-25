import click
import os
from typing import Optional

def get_interactive_input(prompt_text: str = "Please enter text (save and exit editor to submit):") -> Optional[str]:
    """
    Opens an editor for the user to input multiline text.
    """
    return click.edit(text=f"# {prompt_text}\n")

def confirm_action(prompt_text: str) -> bool:
    """
    Asks the user for confirmation (y/n).
    """
    return click.confirm(prompt_text, default=True)

def select_option(prompt_text: str, options: list[str]) -> str:
    """
    Asks the user to select from a list of options.
    """
    click.echo(prompt_text)
    for i, opt in enumerate(options):
        click.echo(f"{i+1}. {opt}")
    
    choice = click.prompt("Enter choice", type=int, default=1)
    if 1 <= choice <= len(options):
        return options[choice-1]
    return options[0]
