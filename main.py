import typer
from rich import print as rprint

def main(first_name: str, last_name: str):
    rprint(f"Hello [italic red]{first_name} {last_name}[/italic red]")

if __name__ == "__main__":
    typer.run(main)
