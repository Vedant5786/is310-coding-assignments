# rich_example.py
# Small practice file from the virtual environments lesson. It shows Rich
# printing styled text and a table.

from rich import print
from rich.console import Console
from rich.table import Table

print("[bold magenta]Hello, World![/bold magenta] :sparkles:")

console = Console()
table = Table(title="Movies")
table.add_column("Title", style="cyan")
table.add_column("Year", justify="right")
table.add_row("Rudy", "1993")
table.add_row("The Blind Side", "2009")
console.print(table)
